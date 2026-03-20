import re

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
            parts = re.split(r'[-|]', line, 1)
            role = parts[0].strip()
            rest = parts[1].strip()
            
            year = ""
            company = rest
            if ' at ' in rest.lower():
                sub_parts = re.split(r'(?i)\bat\b', rest, 1)
                year = sub_parts[0].strip()
                company = sub_parts[1].strip()
                
            current_exp = {
                "role": role[:80],
                "company": company[:80],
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
            parts = re.split(r'[-:]', line, 1)
            current_proj = {
                "name": parts[0].strip()[:80],
                "desc": parts[1].strip()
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

exp_text = "Data Science Intern - 2 months at Tech Analytics Pvt Ltd"
proj_text = "Student Performance Predictor - ML model to predict student grades."

print("Exp:", parse_experience(exp_text))
print("Proj:", parse_projects(proj_text))
