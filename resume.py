from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, 'Page ' + str(self.page_no()), 0, 0, 'C')

    def section_title(self, label):
        self.set_font('Arial', 'B', 12)
        self.set_text_color(0, 0, 0)
        self.ln(5)
        self.cell(0, 6, label, 0, 1, 'L')
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(2)

    def project_header(self, name, tech_stack, date, location):
        self.set_font('Arial', 'B', 11)
        self.cell(140, 5, name, 0, 0, 'L')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, date, 0, 1, 'R')
        
        self.set_font('Arial', 'I', 9)
        self.cell(140, 5, tech_stack, 0, 0, 'L')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, location, 0, 1, 'R')
        self.ln(1)

    def education_entry(self, school, location, degree, date):
        self.set_font('Arial', 'B', 11)
        self.cell(140, 5, school, 0, 0, 'L')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, location, 0, 1, 'R')
        
        self.set_font('Arial', '', 10)
        self.cell(140, 5, degree, 0, 0, 'L')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, date, 0, 1, 'R')
        self.ln(2)

    def responsibility_entry(self, role, org, event, date):
        self.set_font('Arial', 'B', 11)
        self.cell(140, 5, f"{role} | {org}", 0, 0, 'L')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, date if date else "", 0, 1, 'R')
        
        if event:
            self.set_font('Arial', 'I', 10)
            self.cell(0, 5, event, 0, 1, 'L')
        self.ln(1)

    def bullet_point_rich(self, text):
        self.set_font('Arial', '', 10)
        self.cell(5) 
        self.write(5, chr(149) + " ") 
        
        parts = text.split('**')
        for i, part in enumerate(parts):
            if i % 2 == 1: 
                self.set_font('Arial', 'B', 10)
                self.write(5, part)
            else: 
                self.set_font('Arial', '', 10)
                self.write(5, part)
        self.ln(5)

# --- DATA PREPARATION ---

skills_data = [
    ("Languages", "C, C++, Python, Java, JavaScript (ES6+)"),
    ("Web/Frameworks", "React.js, Node.js, Tailwind CSS, Flutter, HTML5, CSS3"),
    ("Databases", "MongoDB, MySQL, Firebase"),
    ("Tools/DevOps", "Git, GitHub, Linux (Kali/Ubuntu), VS Code, Postman")
]

projects_data = [
    {
        "name": "TwoRizz - Tourism Information Platform",
        "tech": "HTML, CSS, JavaScript, Responsive Design",
        "date": "Jan 2024 -- Mar 2024",
        "location": "",
        "link": "github.com/Jayshri-Thagunna/TwoRizz",
        "bullets": [
            "Developed a full-featured tourism platform featuring **verified attractions**, real-time cost estimation, and location mapping.",
            "Implemented a **mobile-first responsive UI** ensuring 100% cross-browser compatibility and seamless user experience."
        ]
    },
    {
        "name": "Edu Marg - Digital Career Guidance System",
        "tech": "Flutter, Firebase, MongoDB, Dart",
        "date": "Oct 2025",
        "location": "",
        "link": "",
        "bullets": [
            "Architected a cross-platform guidance system providing **aptitude-based course mapping** and structured higher education data.",
            "Built secure **student profiling** modules and integrated data flows for personalized career path recommendations."
        ]
    }
]

certs_data = [
    ("Agentic AI Specialist", "Capabl India", "Sep 2025"),
    ("Generative AI Fundamentals", "Google", "Jan 2025"),
    ("Prompt Design in Vertex AI", "Google Cloud", "Aug 2024"),
    ("Develop Gen AI Apps with Gemini & Streamlit", "Google Cloud", "Jul 2024")
]

education_data = [
    ("Lovely Professional University (LPU)", "Phagwara, Punjab", "Master of Computer Applications (MCA)", "Aug. 2025 -- Present"),
    ("Soban Singh Jeena University (SSJU)", "Almora, Uttarakhand", "Bachelor of Computer Applications (BCA)", "July 2022 -- July 2025"),
    ("G.I.C. Askote (Uttarakhand Board)", "Pithoragarh, Uttarakhand", "Intermediate (12th Grade) | 65%", "Completed"),
    ("G.I.C. Askote (Uttarakhand Board)", "Pithoragarh, Uttarakhand", "High School (10th Grade) | 80%", "Completed"),
]

resp_data = [
    {
        "role": "Vice-President",
        "org": "Sports Club, School of Computer Applications",
        "event": "LPU Annual Sports Meet",
        "date": "2025 - Present",
        "bullets": ["Leading club operations and coordinating inter-departmental sports events for 500+ students."]
    },
    {
        "role": "Team Leader",
        "org": "InnoStart Hackathon",
        "event": "Prototype Development Phase",
        "date": "2024",
        "bullets": ["Managed a cross-functional team to build an MVP under a 48-hour deadline, focusing on scalability."]
    }
]

achievements_data = [
    ("Gear Up Season 4 Hackathon", ["Ranked in the **Top 10** nationally for designing an innovative scalable solution."]),
    ("Open Source Contributions", ["Active contributor to web-based projects; maintainer of various repos at **github.com/Jayshri-Thagunna**."])
]

# --- PDF GENERATION ---

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# HEADER
pdf.set_font('Arial', 'B', 24)
pdf.cell(0, 10, 'Jayshri Thagunna', 0, 1, 'C')

pdf.set_font('Arial', '', 10)
contact_line1 = "Contact: +91 8630706716  |  Email: thagunnajayshri02@gmail.com"
contact_line2 = "LinkedIn: linkedin.com/in/jayshri-thagunna-680a283a3  |  GitHub: github.com/Jayshri-Thagunna"
pdf.cell(0, 5, contact_line1, 0, 1, 'C')
pdf.cell(0, 5, contact_line2, 0, 1, 'C')

# 1. PROJECTS
pdf.section_title('Projects')
for proj in projects_data:
    pdf.project_header(proj['name'], proj['tech'], proj['date'], proj['location'])
    if proj['link']:
        pdf.set_font('Arial', 'I', 9)
        pdf.cell(5)
        pdf.cell(0, 4, f"Repo: {proj['link']}", 0, 1)
    for bullet in proj['bullets']:
        pdf.bullet_point_rich(bullet)
    pdf.ln(2)

# 2. CERTIFICATIONS
pdf.section_title('Certifications')
for cert_name, issuer, date in certs_data:
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 5, cert_name, 0, 1, 'L')
    pdf.set_font('Arial', '', 10)
    pdf.cell(110, 5, issuer, 0, 0, 'L')
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(0, 5, f"{date}", 0, 1, 'R')
pdf.ln(2)

# 3. TECHNICAL SKILLS
pdf.section_title('Technical Skills')
for category, items in skills_data:
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(40, 5, category + ": ", 0, 0)
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 5, items)
pdf.ln(2)

# 4. DIGITAL EXISTENCE & ACHIEVEMENTS
pdf.section_title('Digital Existence & Achievements')
for title, bullets in achievements_data:
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 5, title, 0, 1)
    for bullet in bullets:
        pdf.bullet_point_rich(bullet)
    pdf.ln(1)

# 5. POSITIONS OF RESPONSIBILITY
pdf.section_title('Positions of Responsibility')
for item in resp_data:
    pdf.responsibility_entry(item['role'], item['org'], item['event'], item['date'])
    for bullet in item['bullets']:
        pdf.bullet_point_rich(bullet)
    pdf.ln(2)

# 6. LANGUAGES
pdf.section_title('Language Proficiency')
pdf.set_font('Arial', 'B', 10)
pdf.cell(40, 5, "Fluent: ", 0, 0)
pdf.set_font('Arial', '', 10)
pdf.cell(0, 5, "English, Hindi, Kumauni (Regional)", 0, 1)
pdf.ln(2)

# 7. ACADEMIC QUALIFICATION
pdf.section_title('Academic Qualification')
for school, loc, degree, date in education_data:
    pdf.education_entry(school, loc, degree, date)

# Output
pdf.output('Jayshri_Thagunna_CV.pdf')
print("PDF generated successfully as 'Jayshri_Thagunna_CV.pdf'")
