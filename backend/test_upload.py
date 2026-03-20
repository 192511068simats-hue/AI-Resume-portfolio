import requests
from reportlab.pdfgen import canvas

# Generate a mock PDF matching the user's
pdf_path = 'test_resume.pdf'
c = canvas.Canvas(pdf_path)
c.drawString(100, 750, "ARJUN KUMAR")
c.drawString(100, 730, "Email: arjun.kumar@example.com | Phone: +91 9123456780")
c.drawString(100, 710, "OBJECTIVE")
c.drawString(100, 690, "Enthusiastic Data Science student aiming to build intelligent systems.")
c.drawString(100, 670, "EDUCATION")
c.drawString(100, 650, "B.Tech Information Technology - ABC Institute")
c.drawString(100, 630, "SKILLS")
c.drawString(100, 610, "Python, Machine Learning, SQL, Power BI, Pandas, NumPy")
c.drawString(100, 590, "PROJECTS")
c.drawString(100, 570, "Student Performance Predictor - ML model to predict student grades.")
c.drawString(100, 550, "EXPERIENCE")
c.drawString(100, 530, "Data Science Intern - 2 months at Tech Analytics Pvt Ltd")
c.save()

# Upload to the local server
url = 'http://127.0.0.1:5000/api/upload-resume'
try:
    with open(pdf_path, 'rb') as f:
        print(f"Uploading {pdf_path} to {url}...")
        files = {'file': (pdf_path, f, 'application/pdf')}
        response = requests.post(url, files=files)
        
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.json()}")
except Exception as e:
    print(f"Error occurred: {e}")
