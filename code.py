from dotenv import load_dotenv
import streamlit
import langchain
from langchain_google_genai import ChatGoogleGenerativeAI

import os

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=api_key
)
response = llm.invoke(
    "Explain machine learning in simple words"
)

print(response.content)

