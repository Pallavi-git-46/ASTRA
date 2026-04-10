from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import html

def generate_pdf(text, ai_score, similarity, suspicion):
    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("ASTRA REPORT", styles["Title"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Extracted Text:", styles["Heading2"]))
    safe_text = html.escape(text)
    content.append(Paragraph(safe_text, styles["Normal"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"AI Score: {round(ai_score, 3)}", styles["Normal"]))
    content.append(Paragraph(f"Handwriting Similarity: {round(similarity, 3)}", styles["Normal"]))
    content.append(Paragraph(f"Suspicion Score: {round(suspicion, 3)}", styles["Normal"]))
    content.append(Spacer(1, 10))

    if suspicion > 0.6:
        result = "HIGH SUSPICION"
    elif suspicion > 0.4:
        result = "MEDIUM SUSPICION"
    else:
        result = "LOW SUSPICION"

    content.append(Paragraph(f"Final Result: {result}", styles["Heading2"]))

    doc.build(content)
    print("✅ PDF Report Generated: report.pdf")