
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
    Table,
    TableStyle
)


def generate_resume_pdf(resume, template="modern"):
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=35,
        bottomMargin=35
    )

    styles = getSampleStyleSheet()

    themes = {
        "modern": {
            "primary": colors.HexColor("#17365D"),
            "text": colors.HexColor("#333333"),
            "sidebar": colors.HexColor("#EAF0F7")
        },
        "minimal": {
            "primary": colors.black,
            "text": colors.HexColor("#333333"),
            "sidebar": colors.white
        },
        "creative": {
            "primary": colors.HexColor("#FFFFFF"),
            "text": colors.HexColor("#333333"),
            "sidebar": colors.HexColor("#17365D")
        }
    }

    if template not in themes:
        raise ValueError("Invalid template. Choose modern, minimal or creative.")

    theme = themes[template]

    title_style = ParagraphStyle(
        "ResumeName",
        parent=styles["Title"],
        fontSize=23,
        leading=28,
        textColor=theme["primary"],
        alignment=1 if template != "creative" else 0,
        spaceAfter=8
    )

    heading_style = ParagraphStyle(
        "ResumeHeading",
        parent=styles["Heading2"],
        fontSize=12,
        leading=15,
        textColor=theme["primary"],
        spaceBefore=12,
        spaceAfter=5
    )

    body_style = ParagraphStyle(
        "ResumeBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        textColor=theme["text"],
        spaceAfter=4
    )

    small_style = ParagraphStyle(
        "ResumeSmall",
        parent=body_style,
        fontSize=8,
        leading=11
    )

    story = []

    def add_section(title):
        story.append(Paragraph(escape(title.upper()), heading_style))
        story.append(
            HRFlowable(
                width="100%",
                thickness=0.8,
                color=theme["primary"],
                spaceAfter=6
            )
        )

    def add_content():
        # Summary
        add_section("Professional Summary")
        story.append(Paragraph(escape(resume.summary), body_style))

        # Education
        add_section("Education")

        for item in resume.education:
            story.append(Paragraph(
                f"<b>{escape(item.degree)}</b>",
                body_style
            ))
            story.append(Paragraph(
                f"{escape(item.institution)} | {escape(item.year)}",
                small_style
            ))

            if item.percentage:
                story.append(Paragraph(
                    escape(item.percentage),
                    small_style
                ))

            story.append(Spacer(1, 5))

        # Skills
        add_section("Technical Skills")
        story.append(
            Paragraph(
                escape(" • ".join(resume.skills)),
                body_style
            )
        )

        # Experience
        if resume.experience:
            add_section("Experience")

            for item in resume.experience:
                story.append(Paragraph(
                    f"<b>{escape(item.role)}</b> - "
                    f"{escape(item.company)}",
                    body_style
                ))
                story.append(Paragraph(
                    escape(item.duration),
                    small_style
                ))
                story.append(Paragraph(
                    escape(item.description),
                    body_style
                ))
                story.append(Spacer(1, 6))

        # Projects
        if resume.projects:
            add_section("Projects")

            for item in resume.projects:
                story.append(Paragraph(
                    f"<b>{escape(item.title)}</b>",
                    body_style
                ))
                story.append(Paragraph(
                    escape(item.description),
                    body_style
                ))
                story.append(Paragraph(
                    "<b>Technologies:</b> " +
                    escape(", ".join(item.technologies)),
                    small_style
                ))
                story.append(Spacer(1, 6))

    # Header
    contact = " | ".join(
        value for value in [
            resume.email,
            resume.phone,
            resume.location
        ] if value
    )

    if template == "modern":
        story.append(Paragraph(escape(resume.name), title_style))
        story.append(Paragraph(escape(contact), small_style))

        if resume.linkedin:
            story.append(Paragraph(
                escape(resume.linkedin),
                small_style
            ))

        story.append(Spacer(1, 8))
        story.append(HRFlowable(
            width="100%",
            color=theme["primary"],
            thickness=1.5
        ))

        add_content()

    elif template == "minimal":
        story.append(Paragraph(escape(resume.name), title_style))
        story.append(Paragraph(escape(contact), small_style))

        if resume.linkedin:
            story.append(Paragraph(
                escape(resume.linkedin),
                small_style
            ))

        add_content()

    else:
        # Creative template: colored header and two-column layout
        name_style = ParagraphStyle(
            "CreativeName",
            parent=title_style,
            textColor=colors.white,
            alignment=0
        )

        header = Table(
            [[
                Paragraph(escape(resume.name), name_style)
            ]],
            colWidths=[A4[0] - 80]
        )

        header.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), theme["sidebar"]),
            ("LEFTPADDING", (0, 0), (-1, -1), 14),
            ("RIGHTPADDING", (0, 0), (-1, -1), 14),
            ("TOPPADDING", (0, 0), (-1, -1), 12),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 12)
        ]))

        story.append(header)
        story.append(Spacer(1, 8))

        story.append(Paragraph(escape(contact), small_style))

        if resume.linkedin:
            story.append(Paragraph(
                escape(resume.linkedin),
                small_style
            ))

        story.append(Spacer(1, 8))
        add_content()

    document.build(story)
    buffer.seek(0)

    return buffer
