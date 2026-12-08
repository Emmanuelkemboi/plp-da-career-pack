"""
Generate the PLP Data Analytics Career Pack.
Run from the repository root with: python generate_career_pack.py
Requires: pip install reportlab
"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.units import mm

ROOT = Path(__file__).resolve().parent
CV_DIR = ROOT / "cv"
CV_DIR.mkdir(exist_ok=True)

# Keep the README.md, interview_prep.md and mock_interview_reflection.md
# content in this script's accompanying source, or edit those files directly.
# This PDF generator creates cv/Emmanuel_Kemboi_CV.pdf.

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="NameCustom", parent=styles["Title"],
    fontSize=19, leading=22, textColor=colors.HexColor("#17324D"), spaceAfter=4))
styles.add(ParagraphStyle(name="SectionCustom", parent=styles["Heading2"],
    fontSize=10.5, leading=13, textColor=colors.HexColor("#17324D"),
    spaceBefore=7, spaceAfter=3))
styles.add(ParagraphStyle(name="SmallCustom", parent=styles["BodyText"],
    fontSize=8.5, leading=11, spaceAfter=3))

story = [
    Paragraph("EMMANUEL KEMBOI", styles["NameCustom"]),
    Paragraph("Nairobi, Kenya | +254 100 461 235 | emmauelkemboilagat@gmail.com<br/>"
              "github.com/Emmanuelkemboi | linkedin.com/in/kiprono-emmanuel-506103315",
              styles["SmallCustom"]),
    Paragraph("JUNIOR DATA ANALYST | PYTHON | SQL | DATA VISUALISATION", styles["SectionCustom"]),
    Paragraph("Software Engineering graduate with practical project experience using Python, pandas, "
              "NumPy, SQL and Jupyter Notebook for data cleaning, exploratory analysis and reporting.",
              styles["SmallCustom"]),
    Paragraph("DATA ANALYTICS PROJECTS", styles["SectionCustom"]),
    Paragraph("• Agricultural Food Security capstone: audited 217,487 crop-observation records and "
              "built Python/pandas and SQL workflows to examine production, yield and geographic "
              "screening priorities.<br/>"
              "• Duka transaction cleaning: reduced 612 source rows to 600 analysis-ready rows; "
              "addressed 22 missing amounts and 12 duplicate transaction IDs using pandas.<br/>"
              "• Rainfall advisory analysis: used Python, NumPy and pandas to explore rainfall patterns "
              "and document data-quality limitations.<br/>"
              "• Student EDA and board report: structured univariate, bivariate and multivariate analysis "
              "and prepared board-oriented reporting.",
              styles["SmallCustom"]),
    Paragraph("TECHNICAL SKILLS", styles["SectionCustom"]),
    Paragraph("Python, pandas, NumPy, SQL, Jupyter Notebook, Excel, Git, GitHub, data cleaning, "
              "EDA, descriptive statistics, data visualisation and documentation.",
              styles["SmallCustom"]),
    Paragraph("EXPERIENCE", styles["SectionCustom"]),
    Paragraph("<b>AI Automation & Executive Operations Specialist | Remote / Freelance | Jan 2024–Present</b><br/>"
              "Supported founders with inbox and calendar coordination, research, meeting summaries, "
              "task tracking and AI-enabled workflow improvements.",
              styles["SmallCustom"]),
    Paragraph("<b>Data & Systems Trainee / Project Support | i3 Academy & PromptBI | Oct 2024–May 2026</b><br/>"
              "Supported practical data and systems projects, analysis workflows and documentation.",
              styles["SmallCustom"]),
    Paragraph("EDUCATION", styles["SectionCustom"]),
    Paragraph("<b>Bachelor's Degree in Software Engineering</b> | 2021–2025<br/>"
              "<b>Master's Degree in Artificial Intelligence Engineering</b> | Open University of Kenya, in progress",
              styles["SmallCustom"]),
]
SimpleDocTemplate(str(CV_DIR / "Emmanuel_Kemboi_CV.pdf"), pagesize=A4,
    rightMargin=16*mm, leftMargin=16*mm, topMargin=13*mm, bottomMargin=13*mm).build(story)
print("Career-pack CV generated in cv/Emmanuel_Kemboi_CV.pdf")
