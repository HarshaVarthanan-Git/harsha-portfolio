"""Generate the portfolio résumé PDF. Requires reportlab."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

ROOT = Path(__file__).resolve().parents[1]
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Name", fontName="Helvetica-Bold", fontSize=23, leading=28,
                          textColor=colors.HexColor("#172638"), alignment=TA_CENTER))
styles.add(ParagraphStyle(name="Contact", fontSize=9, leading=14, alignment=TA_CENTER,
                          textColor=colors.HexColor("#165c64")))
styles.add(ParagraphStyle(name="Section", fontName="Helvetica-Bold", fontSize=12, leading=16,
                          textColor=colors.HexColor("#165c64"), spaceBefore=13, spaceAfter=5))
styles.add(ParagraphStyle(name="Entry", fontName="Helvetica-Bold", fontSize=10.5, leading=14,
                          textColor=colors.HexColor("#172638"), spaceBefore=5))
styles.add(ParagraphStyle(name="BodyText2", fontSize=10, leading=15,
                          textColor=colors.HexColor("#344456"), spaceAfter=4))
story = []
def p(text, style="BodyText2"):
    story.append(Paragraph(text, styles[style]))
def section(text):
    p(text, "Section")
def entry(title, body):
    p(title, "Entry")
    p(body)

p("Harsha Varthanan S", "Name")
p("Software Engineer | Java, Backend &amp; Full Stack", "Contact")
p('Madurai · <a href="mailto:s.harshavarthanan1109@gmail.com">Email</a> · '
  '<a href="https://github.com/HarshaVarthanan-Git">GitHub</a> · '
  '<a href="https://www.linkedin.com/in/srhv/">LinkedIn</a>', "Contact")
story.append(Spacer(1, 12))
story.append(HRFlowable(width="100%", color=colors.HexColor("#d6dfe3")))
section("Profile")
p("Software engineer focused on Java, backend workflows and full stack applications. "
  "Projects include role based request management, a Java social application and coding assessments.")
section("Experience")
entry("Full Stack In-House Intern | Velammal College of Engineering and Technology",
      "June 2024 - July 2024 · Madurai<br/>Developed a PHP and MySQL system for student on-duty requests, "
      "including submission, approval and tracking workflows.")
section("Projects")
entry("OD Management System | Next.js, React, Firebase",
      "Extended the on-duty workflow with role specific dashboards, sequential approvals and certificate uploads. "
      "The Next.js version is a later local implementation; the public repository contains the earlier PHP version.")
entry("Social Sphere | Java, JDK HTTP server",
      "Built a social application prototype with authentication, posts, groups and a feed ranked by follows, "
      "interests and interactions. Uses an in-memory store.")
entry("Code Hub | PHP, MySQL",
      "Developed a coding assessment prototype with test administration, submissions and external "
      "execution adapters. End to end use requires a database and provider configuration.")
section("Skills")
p("Languages: Java, JavaScript, PHP, C<br/>"
  "Frameworks and tools: Next.js, React, Firebase, Git, GitHub Actions<br/>"
  "Data and web: MySQL, Firestore, HTML, CSS, HTTP")
section("Education")
entry("B.E. Computer Science | Velammal College of Engineering and Technology",
      "2022 - 2026 · Madurai")
entry("HSC | Jeevana International School", "2021 - 2022")

doc = SimpleDocTemplate(str(ROOT / "resume.pdf"), pagesize=(8.27 * inch, 11.69 * inch),
                        rightMargin=0.75 * inch, leftMargin=0.75 * inch,
                        topMargin=0.65 * inch, bottomMargin=0.6 * inch,
                        title="Harsha Varthanan S | Resume", author="Harsha Varthanan S")
doc.build(story)
