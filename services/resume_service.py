
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)


def generate_resume_pdf(resume):
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "Name",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#17365D"),
        alignment=1,
        spaceAfter=6
    )

    heading_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontSize=12,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=12,
        spaceAfter=5
    )

    body_style = styles["BodyText"]
    story = []

    # Personal details
    story.append(Paragraph(escape(resume.name), title_style))

    contact = (
        f"{escape(resume.email)} | "
        f"{escape(resume.phone)} | "
        f"{escape(resume.location)}"
    )
    story.append(Paragraph(contact, body_style))

    if resume.linkedin:
        story.append(Paragraph(escape(resume.linkedin), body_style))

    story.append(Spacer(1, 12))
    story.append(HRFlowable(width="100%", color=colors.grey))

    # Summary
    story.append(Paragraph("Professional Summary", heading_style))
    story.append(Paragraph(escape(resume.summary), body_style))

    # Education
    story.append(Paragraph("Education", heading_style))

    for item in resume.education:
        text = (
            f"<b>{escape(item.degree)}</b><br/>"
            f"{escape(item.institution)} | "
            f"{escape(item.year)}"
        )

        if item.percentage:
            text += f" | {escape(item.percentage)}"

        story.append(Paragraph(text, body_style))
        story.append(Spacer(1, 5))

    # Skills
    story.append(Paragraph("Technical Skills", heading_style))
    story.append(
        Paragraph(escape(", ".join(resume.skills)), body_style)
    )

    # Experience
    if resume.experience:
        story.append(Paragraph("Experience", heading_style))

        for item in resume.experience:
            story.append(Paragraph(
                f"<b>{escape(item.role)}</b> - {escape(item.company)}",
                body_style
            ))
            story.append(Paragraph(escape(item.duration), body_style))
            story.append(Paragraph(escape(item.description), body_style))
            story.append(Spacer(1, 8))

    # Projects
    if resume.projects:
        story.append(Paragraph("Projects", heading_style))

        for item in resume.projects:
            story.append(Paragraph(f"<b>{escape(item.title)}</b>", body_style))
            story.append(Paragraph(escape(item.description), body_style))
            story.append(Paragraph(
                "Technologies: " + escape(", ".join(item.technologies)),
                body_style
            ))
            story.append(Spacer(1, 8))

    document.build(story)
    buffer.seek(0)

    return buffer
