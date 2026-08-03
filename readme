# AI-Assisted Grading System

## Overview

The AI-Assisted Grading System is a Generative AI-based application designed to evaluate open-ended exam answers consistently and efficiently.

The system uses Large Language Models (LLMs) to compare student answers with reference answers, generate scores, identify missing concepts, and provide constructive feedback.

The application was developed to support teaching assistants and instructors by reducing repetitive grading effort while maintaining human validation.

---

# Features

- AI-powered evaluation of open-ended answers
- Comparison between student answers and model answers
- Automated scoring
- Identification of missing concepts
- Feedback generation
- Support for multiple file formats:
  - PDF
  - DOCX
  - XLSX
  - TXT
- Automated PDF evaluation reports
- Grading history tracking
- Streamlit-based user interface

---

# Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | User interface |
| LangChain | LLM workflow orchestration |
| Gemini 2.5 Flash | Generative AI evaluation |
| PyMuPDF | PDF text extraction |
| Python-docx | DOCX processing |
| Pandas | Data processing |
| ReportLab | PDF generation |
| Pydantic | Data validation |

---

# Project Architecture

```
                User
                  |
                  |
            Streamlit UI
                  |
                  |
        ---------------------
        |                   |
 Model Answer        Student Answer
        |                   |
        ---------------------
                  |
                  |
          Document Extraction
          (PDF/DOCX/XLSX/TXT)
                  |
                  |
          LangChain Pipeline
                  |
                  |
          Gemini 2.5 Flash LLM
                  |
                  |
          AI Evaluation Output
                  |
        ---------------------
        |                   |
     Score             Feedback
     Missing          Suggestions
     Concepts
                  |
                  |
          PDF Report Generation
```

---

# Project Setup

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/AI-Assisted-Grading-System.git

cd AI-Assisted-Grading-System
```

---

# 2. Create Virtual Environment

Create a Python virtual environment named `grade`.

```bash
python3 -m venv grade
```

Activate environment:

### Mac/Linux

```bash
source grade/bin/activate
```

### Windows

```bash
grade\Scripts\activate
```

---

# 3. Select Python Interpreter in VS Code

In VS Code:

```
Command Palette
        |
        ↓
Python: Select Interpreter
        |
        ↓
grade/bin/python
```

---

# 4. Install Dependencies

Create a `requirements.txt` file:

```txt
python-dotenv
streamlit
langchain
langchain-community
langchain-google-genai
pydantic
google-generativeai
pandas
openpyxl
python-docx
pymupdf
reportlab
```

Install packages:

```bash
pip install -r requirements.txt
```

---

# 5. Configure API Key

Create a `.env` file in the project directory:

```
GOOGLE_API_KEY=your_gemini_api_key
```

The API key is loaded securely using:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
```

---

# Running the Application

Start Streamlit:

```bash
streamlit run app.py
```

The application will open:

```
http://localhost:8501
```

---

# Application Workflow

## Step 1: Upload Inputs

The user provides:

- Student name
- Subject name
- Exam question
- Model answer
- Student answer
- Maximum marks


## Step 2: Document Processing

Uploaded files are converted into text.

Supported formats:

```
PDF
DOCX
XLSX
TXT
```


Example:

```python
def extract_text(file):

    if file_type == "pdf":
        extract PDF content

    elif file_type == "docx":
        extract Word content

    elif file_type == "xlsx":
        extract Excel content
```

---

# Step 3: AI Evaluation

The system sends the extracted information to Gemini using LangChain.

Example prompt:

```text
You are an expert professor grading exam answers.

Compare the student's answer with the model answer.

Evaluate:

1. Correct concepts
2. Missing concepts
3. Score
4. Feedback
```

---

# Step 4: Generate Evaluation

The AI produces:

```
Score:
85/100

Strengths:
- Correct understanding of concepts
- Good explanation

Missing Points:
- Did not include practical examples

Feedback:
Improve technical depth.
```

---

# Step 5: Generate PDF Report

The system creates a downloadable PDF:

```
reports/

student_report.pdf
```

The report contains:

- Student information
- Evaluation results
- Score
- Feedback
- Improvement suggestions

---

# Folder Structure

```
AI-Assisted-Grading-System/

│
├── app.py
├── grading.py
├── prompts.py
├── document_reader.py
├── report_generator.py
├── storage.py
├── model.py
│
├── requirements.txt
├── .env
├── .gitignore
│
├── reports/
│
└── history/
```

---

# Responsible AI Approach

The system was designed as an AI assistant, not a replacement for human evaluation.

Validation process:

- Manually evaluated sample assignments
- Compared AI-generated scores with manual grading
- Refined prompts for better consistency
- Reviewed AI feedback before finalizing grades

Human review remains the final decision-maker.

---

# Future Improvements

- Add plagiarism/similarity detection with previous assignments
- Add multilingual answer evaluation
- Add analytics dashboard for student performance
- Add database storage instead of CSV
- Implement structured JSON output using Pydantic models
- Deploy application on cloud platforms

---

# Run Command

```bash
streamlit run app.py
```