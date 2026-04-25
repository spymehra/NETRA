from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(report_text, filename="netra_report.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = [Paragraph(line, styles["Normal"]) for line in report_text.split("\n")]
    doc.build(story)

    return filename