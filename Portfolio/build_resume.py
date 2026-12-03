#!/usr/bin/env python3
"""Build the one-page technical resume (Portfolio/resume.pdf).

Author : Jatin Sharma (Roll No 2601060093)
Requires: reportlab (pip install reportlab)

The phone number is intentionally omitted because this repository is public.
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

OUT = Path(__file__).resolve().parent / "resume.pdf"

NAVY = colors.HexColor("#1F3864")
BLUE = colors.HexColor("#2E75B6")
GREY = colors.HexColor("#444444")

NAME = "Jatin Sharma"
EMAIL = "1.jatin.sharma85@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jatin-sharma-2a42a237a"
GITHUB = "https://github.com/jatinsharma-source"
PORTFOLIO = "https://github.com/jatinsharma-source/DeveloperPortfolio"
LAB3 = "https://github.com/jatinsharma-source/cse103-lab-LAB3"
PROFILE_README = "https://github.com/jatinsharma-source/jatinsharma-source"

style_name = ParagraphStyle(
    "Name", fontName="Helvetica-Bold", fontSize=23, leading=26,
    alignment=TA_CENTER, textColor=NAVY, spaceAfter=2,
)
style_contact = ParagraphStyle(
    "Contact", fontName="Helvetica", fontSize=8.6, leading=12,
    alignment=TA_CENTER, textColor=GREY,
)
style_section = ParagraphStyle(
    "Section", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
    textColor=NAVY, spaceBefore=8, spaceAfter=1,
)
style_body = ParagraphStyle(
    "Body", fontName="Helvetica", fontSize=9.1, leading=11.8,
    textColor=colors.black, alignment=TA_LEFT,
)
style_bullet = ParagraphStyle(
    "Bullet", parent=style_body, leftIndent=12, bulletIndent=2,
    spaceAfter=1.2,
)
style_role = ParagraphStyle(
    "Role", parent=style_body, fontName="Helvetica-Bold", textColor=NAVY,
    spaceBefore=2, spaceAfter=0.5,
)


def link(url, text):
    return f'<link href="{url}" color="#2E75B6">{text}</link>'


def section(title):
    return [
        Paragraph(title.upper(), style_section),
        HRFlowable(width="100%", thickness=0.8, color=NAVY,
                   spaceBefore=0, spaceAfter=3),
    ]


def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(item, style_bullet), leftIndent=12,
                  value="circle") for item in items],
        bulletType="bullet", start="circle", leftIndent=12,
        bulletFontSize=5, bulletOffsetY=1.5,
    )


def build():
    doc = SimpleDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=15 * mm, rightMargin=15 * mm,
        topMargin=13 * mm, bottomMargin=11 * mm,
        title="Jatin Sharma — Technical Resume",
        author=NAME,
        subject="BCA (AI & Data Science) — one-page technical resume",
    )

    story = [
        Paragraph(NAME, style_name),
        Paragraph(
            "Gurugram, Haryana &nbsp;|&nbsp; " + link(f"mailto:{EMAIL}", EMAIL)
            + " &nbsp;|&nbsp; " + link(LINKEDIN, "LinkedIn")
            + " &nbsp;|&nbsp; " + link(GITHUB, "GitHub")
            + " &nbsp;|&nbsp; " + link(f"https://jatinsharma-source.github.io/DeveloperPortfolio/", "Portfolio"),
            style_contact,
        ),
        Spacer(1, 2),
        HRFlowable(width="100%", thickness=1.6, color=NAVY, spaceAfter=2),
    ]

    story += section("Career Objective")
    story.append(Paragraph(
        "First-year BCA (Artificial Intelligence &amp; Data Science) student at "
        "K.R. Mangalam University, Gurugram, building a practical foundation in Python, "
        "Linux, Git/GitHub and REST APIs. Seeking an internship or junior developer role "
        "where I can apply structured documentation, automation and data skills to real projects.",
        style_body,
    ))

    story += section("Education")
    story.append(Paragraph("K.R. Mangalam University — Gurugram, Haryana", style_role))
    story.append(Paragraph(
        "Bachelor of Computer Applications (BCA), Artificial Intelligence &amp; Data Science "
        "&nbsp;|&nbsp; Expected graduation: 2029",
        style_body,
    ))
    story.append(Paragraph(
        "<b>Relevant coursework:</b> Programming in C, Computer Fundamentals &amp; Feature "
        "Engineering, Digital Logic, Engineering Mathematics, Communication Skills.",
        style_body,
    ))

    story += section("Technical Skills")
    skills = [
        ("Languages", "Python, Java, C (basics), Bash / Shell scripting"),
        ("Tools &amp; platforms", "Git, GitHub, Linux (Fedora/Bazzite), VS Code, curl, jq, "
                                  "HackerRank, LeetCode, freeCodeCamp"),
        ("Web &amp; documentation", "HTML, CSS, Markdown, GitHub Pages"),
        ("Concepts", "REST APIs, JSON, version control, file systems, process management, "
                     "binary number systems, defensive scripting"),
    ]
    from reportlab.platypus import Table, TableStyle
    rows = [[Paragraph(f"<b>{label}</b>", style_body), Paragraph(value, style_body)]
            for label, value in skills]
    table = Table(rows, colWidths=[36 * mm, 144 * mm])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    story.append(table)

    story += section("Projects")
    story.append(Paragraph(
        f"DeveloperPortfolio &nbsp;|&nbsp; {link(PORTFOLIO, 'GitHub Repository')}",
        style_role,
    ))
    story.append(Paragraph(
        "Public capstone repository documenting Linux system profiling, two Bash automation "
        "scripts, REST API integration with curl/jq and a Python client, a technical resume, "
        "a six-semester learning roadmap and a responsive GitHub Pages portfolio.",
        style_body,
    ))
    story.append(Paragraph(
        "<b>Tech:</b> Linux, Bash, Python, Git, GitHub, curl, jq, HTML/CSS, Markdown",
        style_body,
    ))

    story.append(Paragraph(
        f"CSE103 Lab — Git, API &amp; Shell Workflows &nbsp;|&nbsp; {link(LAB3, 'GitHub Repository')}",
        style_role,
    ))
    story.append(bullets([
        "Practised the full Git workflow: initialise, stage, commit, branch, merge, resolve a "
        "content conflict, configure a remote and push to GitHub.",
        "Queried the JSONPlaceholder and GitHub REST APIs with curl and formatted the responses "
        "with jq; documented the results in Markdown.",
    ]))

    story.append(Paragraph(
        f"GitHub Profile README &nbsp;|&nbsp; {link(PROFILE_README, 'GitHub Profile')}",
        style_role,
    ))
    story.append(bullets([
        "Maintain a public profile README with a skills table, current learning focus and links "
        "to my lab and portfolio repositories.",
    ]))

    story += section("Certifications &amp; Continuous Learning")
    story.append(bullets([
        "<b>HackerRank Python (Basic)</b> — in progress; target completion before the end of Semester 2.",
        "<b>freeCodeCamp Responsive Web Design</b> — in progress (HTML/CSS fundamentals).",
        "Active practice on LeetCode (Easy) and HackerRank; progress tracked in the repository's PROGRESS.md.",
    ]))

    story += section("Additional Information")
    story.append(Paragraph(
        "<b>Languages:</b> English, Hindi &nbsp;&nbsp;|&nbsp;&nbsp; "
        "<b>Interests:</b> Data Science, Artificial Intelligence, open-source tooling.",
        style_body,
    ))

    doc.build(story)


if __name__ == "__main__":
    build()
    print(f"Wrote {OUT}")
