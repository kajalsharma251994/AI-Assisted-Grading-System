import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import grading_prompt


load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=os.getenv(
        "GOOGLE_API_KEY"
    )
)


chain = grading_prompt | llm



def grade_answer(
        question,
        model_answer,
        student_answer,
        marks
):

    response = chain.invoke(
        {
        "question":question,
        "model_answer":model_answer,
        "student_answer":student_answer,
        "marks":marks
        }
    )


    return response.content