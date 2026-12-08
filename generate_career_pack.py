"""
Generate the PLP Data Analytics Career Pack CV.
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

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="NameCustom",
    parent=styles["Title"],
    fontSize=18,
    leading=21,
    textColor=colors.HexColor("#17324D"),
    spaceAfter=2,
))
styles.add(ParagraphStyle(
    name="SectionCustom",
    parent=styles["Heading2"],
    fontSize=10.5,
    leading=13,
    textColor=colors.HexColor("#17324D"),
    spaceBefore=7,
    spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="SmallCustom",
    parent=styles["BodyText"],
    fontSize=8.8,
    leading=11.5,
    spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="BulletCustom",
    parent=styles["BodyText"],
    fontSize=8.8,
    leading=11.5,
    leftIndent=10,
    firstLineIndent=-8,
    spaceAfter=3.5,
))

story = [
    Paragraph("EMMANUEL KEMBOI", styles["NameCustom"]),
    Paragraph(
        "Nairobi, Kenya | +254 100 461 235 | emmauelkemboilagat@gmail.com<br/>"
        "GitHub: github.com/Emmanuelkemboi | LinkedIn: www.linkedin.com/in/emmanuel-kemboi-915207369",
        styles["SmallCustom"],
    ),
    Paragraph("JUNIOR DATA ANALYST | PYTHON | SQL | DATA VISUALISATION", styles["SectionCustom"]),
    Paragraph(
        "Software Engineering graduate with practical data analytics experience using Python, pandas, "
        "NumPy, SQL, and Jupyter Notebook to clean, audit, analyse, and communicate structured data "
        "for agriculture, fintech, and operational decision-making.",
        styles["SmallCustom"],
    ),
    Paragraph("DATA ANALYTICS PROJECTS", styles["SectionCustom"]),
    Paragraph(
        "• <b>Africa FoodWatch — Agricultural Resilience Capstone (Python, pandas, SQLite, SQL):</b> "
        "Audited and cleaned 217,487 crop-observation records across 16 columns, logging 32,346 missing "
        "values and ranking 4,590 crop-region screening priorities to highlight yield and production gaps.",
        styles["BulletCustom"],
    ),
    Paragraph(
        "• <b>Duka Sales &amp; Agent Data Cleaning (Python, pandas, Jupyter Notebook):</b> "
        "Cleaned and standardised an agent transaction dataset from 612 source rows to 600 analysis-ready "
        "records, resolving 22 missing amounts and 12 duplicate transaction IDs while flagging outliers.",
        styles["BulletCustom"],
    ),
    # Optional: replace "multi-station seasonal" below with your exact row count from the Rainfall notebook
    Paragraph(
        "• <b>Rainfall Analysis &amp; Planting Advisory (Python, NumPy, pandas):</b> "
        "Analysed multi-station seasonal rainfall observations across 100% of reporting periods, "
        "quantifying missing readings and anomalies to define data-quality guardrails for planting advisories.",
        styles["BulletCustom"],
    ),
    Paragraph(
        "• <b>Student Performance EDA &amp; Board Reporting (Python, pandas, Matplotlib, Seaborn):</b> "
        "Conducted univariate, bivariate, and multivariate exploratory analysis across 1,200 student "
        "records, isolating key attendance and study-hour drivers behind pass-rate gaps for a board report.",
        styles["BulletCustom"],
    ),
    Paragraph("TECHNICAL SKILLS", styles["SectionCustom"]),
    Paragraph(
        "<b>Programming &amp; Databases:</b> Python, pandas, NumPy, SciPy, SQL, SQLite, Jupyter Notebook<br/>"
        "<b>Analytics &amp; Visualisation:</b> Data cleaning, quality audits, EDA, descriptive statistics, "
        "KPI scorecards, cohort/RFM analysis, Matplotlib, Seaborn<br/>"
        "<b>Tools &amp; Workflow:</b> Excel, Git, GitHub, technical documentation, stakeholder reporting",
        styles["SmallCustom"],
    ),
    Paragraph("EXPERIENCE", styles["SectionCustom"]),
    Paragraph(
        "<b>AI Automation &amp; Executive Operations Specialist | Remote / Freelance | Jan 2024–Present</b><br/>"
        "Supported founders across international time zones with inbox and calendar coordination, research, "
        "meeting summaries, SOP documentation, and AI-enabled workflow automations.",
        styles["SmallCustom"],
    ),
    Paragraph(
        "<b>Data &amp; Systems Trainee / Project Support | i3 Academy &amp; PromptBI | Oct 2024–May 2026</b><br/>"
        "Built data-processing scripts, supported structured analysis workflows, and authored technical "
        "project documentation and executive reports.",
        styles["SmallCustom"],
    ),
    Paragraph("EDUCATION &amp; TRAINING", styles["SectionCustom"]),
    Paragraph(
        "<b>Master of Science in Artificial Intelligence Engineering</b> | The Open University of Kenya (In progress)<br/>"
        "<b>Bachelor of Science in Software Engineering</b> | Multimedia University of Kenya (2021–2025)<br/>"
        "<b>Data Analysis Programme</b> | Power Learn Project (PLP) (Completed)",
        styles["SmallCustom"],
    ),
]

output_path = CV_DIR / "Emmanuel_Kemboi_CV.pdf"
SimpleDocTemplate(
    str(output_path),
    pagesize=A4,
    rightMargin=16 * mm,
    leftMargin=16 * mm,
    topMargin=13 * mm,
    bottomMargin=13 * mm,
).build(story)
print(f"Career-pack CV generated in {output_path}")