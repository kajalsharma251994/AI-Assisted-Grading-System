from langchain_core.prompts import ChatPromptTemplate


grading_prompt = ChatPromptTemplate.from_template(
"""
You are an expert college professor grading exam answers.

Evaluate the student's answer against the model answer.

Question:
{question}


Model Answer:
{model_answer}


Student Answer:
{student_answer}


Maximum Marks:
{marks}


Provide output in this format:

Score:
(number out of maximum marks)

Strengths:
(list of correct concepts)

Missing Points:
(list of missing important concepts)

Feedback:
(constructive feedback)

"""
)