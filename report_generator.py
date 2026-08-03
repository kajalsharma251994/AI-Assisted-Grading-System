from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib.enums import TA_CENTER

import os



def create_pdf(student, subject, evaluation):


    os.makedirs(
        "reports",
        exist_ok=True
    )


    filename = (
        f"reports/{student}_report.pdf"
    )


    document = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )


    styles = getSampleStyleSheet()


    title_style = styles["Title"]
    title_style.alignment = TA_CENTER


    heading_style = styles["Heading2"]


    body_style = styles["BodyText"]
    body_style.leading = 16


    content=[]



    content.append(
        Paragraph(
            "AI Exam Evaluation Report",
            title_style
        )
    )


    content.append(
        Spacer(1,20)
    )


    info_table = Table(
        [
            ["Student Name", student],
            ["Subject Name", subject]
        ],
        colWidths=[150,250]
    )


    info_table.setStyle(
        TableStyle(
            [
                ("GRID",(0,0),(-1,-1),0.5,None),
                ("VALIGN",(0,0),(-1,-1),"TOP")
            ]
        )
    )


    content.append(
        info_table
    )


    content.append(
        Spacer(1,20)
    )


    content.append(
        Paragraph(
            "Evaluation Result",
            heading_style
        )
    )


    content.append(
        Spacer(1,10)
    )


    # Add previous assignment similarity section

    content.append(
        Paragraph(
            "Matching with Previous Assignments:",
            heading_style
        )
    )


    content.append(
        Paragraph(
            "No previous assignment comparison performed.",
            body_style
        )
    )


    content.append(
        Spacer(1,15)
    )



    for line in evaluation.split("\n"):


        line=line.strip()


        if line:


            content.append(
                Paragraph(
                    line.replace("**",""),
                    body_style
                )
            )


            content.append(
                Spacer(1,6)
            )



    document.build(
        content
    )


    return filename