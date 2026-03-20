import pdfplumber
import re

def parse_resume(file_path):
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
        text = ""

    text_lower = text.lower()
    
    # 1. Skills parsing
    skills = []
    potential_skills = [
        "python", "java", "react", "javascript", "flask", "node.js", "c++", 
        "sql", "mongodb", "docker", "aws", "css", "html", "machine learning", 
        "data science", "typescript", "angular", "vue", "django", "spring boot",
        "kubernetes", "git", "linux", "jenkins", "postgres", "mysql", "agile", "c#"
    ]
    for skill in potential_skills:
        # Use regex border to match exact words
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            skills.append(skill.upper() if len(skill) <= 3 else skill.title())
            
    if not skills:
        skills = ["Communication", "Leadership", "Problem Solving", "Teamwork", "Adaptability"]

    # 2. Extract sections dynamically
    sections = extract_sections(text)
    
    # 3. Parse Experience dynamically
    exp_combined = sections.get("experience", "") + "\n" + sections.get("work history", "") + "\n" + sections.get("employment", "")
    experience = parse_experience(exp_combined)
    if not experience:
        experience = [
            {"role": "Software Professional", "company": "Tech Industry", "year": "Recent"}
        ]

    # 4. Parse Projects dynamically
    projects = parse_projects(sections.get("projects", ""))
    if not projects:
        projects = [
            {"name": "Independent Project", "desc": "Developed a custom application or solution."}
        ]

    extracted_data = {
        "name": extract_name(text) or "Anonymous Professional",
        "title": extract_title(text) or "Software Professional",
        "skills": skills,
        "experience": experience,
        "projects": projects
    }
    
    return extracted_data

def extract_name(text):
    if not text:
        return None
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    for line in lines:
        if len(line.split()) <= 3 and not any(kw in line.lower() for kw in ['resume', 'curriculum', 'cv', 'experience', 'email', 'phone', 'github', 'linkedin']):
            return line.title()
    return None

def extract_title(text):
    if not text:
        return None
    titles = ["engineer", "developer", "manager", "designer", "scientist", "administrator", "analyst", "architect"]
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    for line in lines[:10]:
        if any(t in line.lower() for t in titles) and len(line.split()) <= 5:
            return line.title()
    return None

def extract_sections(text):
    sections = {}
    current_section = "header"
    sections[current_section] = []
    
    keywords = ["experience", "work history", "employment", "projects", "education", "skills", "summary", "objective"]
    
    lines = text.split('\n')
    for line in lines:
        line_clean = line.strip()
        if not line_clean:
            continue
            
        lower_line = line_clean.lower()
        is_header = False
        for kw in keywords:
            if kw in lower_line and len(line_clean.split()) <= 4:
                current_section = kw
                if current_section not in sections:
                    sections[current_section] = []
                is_header = True
                break
                
        if not is_header:
            sections[current_section].append(line_clean)
            
    for k in sections:
        sections[k] = "\n".join(sections[k])
        
    return sections

def parse_experience(exp_text):
    if not exp_text.strip():
        return []
        
    experiences = []
    lines = [l.strip() for l in exp_text.split('\n') if l.strip()]
    
    current_exp = None
    
    for line in lines:
        if '-' in line or '|' in line:
            if current_exp:
                experiences.append(current_exp)
            parts = re.split(r'[-|]', line, maxsplit=1)
            role = parts[0].strip()
            rest = parts[1].strip() if len(parts) > 1 else ""
            
            year = ""
            company = rest
            if ' at ' in rest.lower():
                sub_parts = re.split(r'(?i)\bat\b', rest, maxsplit=1)
                year = sub_parts[0].strip()
                company = sub_parts[1].strip()
                
            current_exp = {
                "role": role[:80],
                "company": company[:80] if company else "Organization",
                "year": year[:50] if year else "Recent"
            }
        else:
            if current_exp is None:
                current_exp = {
                    "role": line[:80],
                    "company": "Organization",
                    "year": "Recent"
                }
                
    if current_exp:
        experiences.append(current_exp)
        
    return experiences

def parse_projects(proj_text):
    if not proj_text.strip():
        return []
    projects = []
    lines = [l.strip() for l in proj_text.split('\n') if l.strip()]
    
    current_proj = None
    for line in lines:
        if '-' in line or ':' in line:
            if current_proj:
                projects.append(current_proj)
            parts = re.split(r'[-:]', line, maxsplit=1)
            current_proj = {
                "name": parts[0].strip()[:80],
                "desc": parts[1].strip() if len(parts) > 1 else ""
            }
        else:
            if current_proj is None:
                current_proj = {"name": line[:80], "desc": ""}
            else:
                if len(line.split()) > 3:
                    current_proj["desc"] += " " + line
                else:
                    projects.append(current_proj)
                    current_proj = {"name": line[:80], "desc": ""}
                    
    if current_proj:
        projects.append(current_proj)
        
    return projects
