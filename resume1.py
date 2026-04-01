from fpdf import FPDF

class PDF(FPDF):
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

    def project_header(self, name, tech_stack, date):
        self.set_font('Arial', 'B', 11)
        self.cell(140, 5, name, 0, 0, 'L')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 5, date, 0, 1, 'R')
        self.set_font('Arial', 'I', 9)
        self.cell(0, 5, tech_stack, 0, 1, 'L')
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
    ("Frontend", "React.js, JavaScript (ES6), HTML5, CSS3, Bootstrap 5"),
    ("Backend & DB", "Node.js, PHP, MySQL, Firebase Authentication"),
    ("Core CS", "Data Structures, Object-Oriented Programming (C++), DBMS"),
    ("Specializations", "IoT Prototyping, Full-Stack Web Dev, UI/UX Design")
]

projects_data = [
    {
        "name": "Job Orbit - Full Stack Job Portal",
        "tech": "PHP, MySQL, JavaScript, Bootstrap",
        "date": "Oct 2025 - Present",
        "bullets": [
            "Architected a comprehensive job board with **Relational Database Design** in MySQL.",
            "Developed **RESTful-style** workflows for real-time application tracking.",
            "Integrated **secure session management** and role-based access for Employers/Seekers."
        ]
    },
    {
        "name": "The Artistic Palette - Creative Portfolio",
        "tech": "HTML, CSS3, JavaScript, AOS Library",
        "date": "April 2024 - Dec 2024",
        "bullets": [
            "Built a high-performance gallery site using **Asynchronous loading** for high-resolution images.",
            "Implemented **custom CSS animations** and ensured mobile-first responsiveness."
        ]
    }
]

# --- PDF GENERATION ---

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# HEADER
pdf.set_font('Arial', 'B', 24)
pdf.cell(0, 10, 'Harshitapreet Kaur', 0, 1, 'C')
pdf.set_font('Arial', '', 10)
pdf.cell(0, 5, "Contact: +91 9888518057  |  Email: harshitak1204@gmail.com", 0, 1, 'C')
pdf.cell(0, 5, "LinkedIn: linkedin.com/in/harshitapreet-kaur  |  GitHub: github.com/Harshita1204", 0, 1, 'C')

# SUMMARY
pdf.section_title('Professional Summary')
pdf.set_font('Arial', '', 10)
summary = ("Award-winning MCA student at Lovely Professional University with two University-Level Hackathon wins. "
           "Expertise in blending creative design with Full-Stack and IoT technical architecture. "
           "Highly skilled in developing clean, efficient code and intuitive user interfaces.")
pdf.multi_cell(0, 5, summary)

# 1. HACKATHONS & ACHIEVEMENTS
pdf.section_title('Hackathons & Achievements')
pdf.bullet_point_rich("Winner - **University Level IoT Hackathon**: Recognized for innovative smart-system prototyping.")
pdf.bullet_point_rich("Winner - **University Level Web Dev Hackathon**: Built a scalable web solution under high-pressure constraints.")
pdf.bullet_point_rich("Professional Certification: **Web Designing Professional** (ISS-PWD).")

# 2. TECHNICAL SKILLS
pdf.section_title('Technical Skills')
for category, items in skills_data:
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(40, 5, category + ": ", 0, 0)
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 5, items)

# 3. KEY PROJECTS
pdf.section_title('Key Projects')
for proj in projects_data:
    pdf.project_header(proj['name'], proj['tech'], proj['date'])
    for bullet in proj['bullets']:
        pdf.bullet_point_rich(bullet)
    pdf.ln(2)

# 4. EDUCATION
pdf.section_title('Education')
pdf.education_entry("Lovely Professional University (LPU)", "Phagwara, Punjab", "Master of Computer Applications (MCA)", "Aug 2025 - Present")
pdf.education_entry("DAV College", "Jalandhar, Punjab", "Bachelor of Computer Applications (75%)", "May 2022 - June 2025")
pdf.education_entry("Guru Amar Dass Public School", "Jalandhar, Punjab", "Senior Secondary (12th) - 75%", "2021 - 2022")
pdf.education_entry("Guru Amar Dass Public School", "Jalandhar, Punjab", "Matriculation (10th) - 82%", "2019 - 2020")

# 5. INTERESTS
pdf.section_title('Interests')
pdf.set_font('Arial', '', 10)
pdf.cell(0, 5, "IoT Prototyping, UI/UX Design, Traditional Oil Painting, Open Source Contribution", 0, 1)

# Output
pdf.output('Harshitapreet_Kaur_CV.pdf')
print("Final Version PDF generated successfully!")