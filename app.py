import streamlit as st

from document_reader import extract_text
from grading import grade_answer
from storage import save_history
from report_generator import create_pdf


st.title(
    "AI Exam Assessment System"
)


student = st.text_input(
    "Student Name"
)


subject = st.text_input(
    "Subject Name"
)


question = st.text_area(
    "Question"
)


marks = st.number_input(
    "Maximum Marks",
    min_value=1,
    max_value=100,
    value=100
)


st.subheader(
    "Model Answer"
)


model_file = st.file_uploader(
    "Upload Model Answer",
    type=[
        "pdf",
        "docx",
        "xlsx",
        "txt"
    ]
)


model_text = st.text_area(
    "Or Enter Model Answer"
)



st.subheader(
    "Student Answer"
)


student_file = st.file_uploader(
    "Upload Student Answer",
    type=[
        "pdf",
        "docx",
        "xlsx",
        "txt"
    ]
)


student_text = st.text_area(
    "Or Enter Student Answer"
)



if st.button(
    "Evaluate"
):

    if model_file:

        model_text = extract_text(
            model_file
        )


    if student_file:

        student_text = extract_text(
            student_file
        )


    result = grade_answer(
        question,
        model_text,
        student_text,
        marks
    )


    st.subheader(
        "Evaluation Result"
    )


    st.write(result)


    save_history(
        {
        "student": student,
        "subject": subject,
        "question": question,
        "score": result,
        "answer": student_text
        }
    )


    pdf = create_pdf(
        student,
        subject,
        result
    )


    st.success(
        "Evaluation Completed"
    )


    with open(pdf,"rb") as f:

        st.download_button(
            "Download PDF Report",
            f,
            file_name=pdf
        )