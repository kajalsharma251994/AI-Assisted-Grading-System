# AI-Assisted Grading System

## Overview

This project leverages Generative AI using gemini-2.5-flash, and LangChain to tackle a real-world problem: Consistent Answer Checking for Open-Ended Questions for assignments. By integrating Streamlit for an intuitive user interface, the project allows users to compare student answers with model answers, ensuring consistency and fairness in grading. The solution mimics a human teacher’s evaluation process while eliminating bias, providing feedback on both the content and language of the student’s answer.

## Background and Problem Statement

In educational settings, consistency in grading is crucial. While a single teacher can maintain uniformity, variations arise when multiple assessors evaluate the same answers, particularly in competitive exams. This inconsistency can lead to unfair outcomes, even with predefined model answers and grading rubrics. Our system aims to address this challenge by automating the evaluation of open-ended answers with the help of large language models (LLMs).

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

## Solution Approach

I developed an AI-Assisted Grading System using Generative AI, LangChain, Gemini 2.5 Flash, and Streamlit.

The application evaluates student responses by comparing them with instructor-provided model answers and generates structured feedback similar to an instructor's review process.

The system performs the following tasks:

- Compares student answers against reference answers to evaluate conceptual understanding.
- Identifies correctly covered concepts and missing important points.
- Generates a score based on answer quality and coverage of expected concepts.
- Provides constructive feedback to help students understand areas of improvement.
- Generates downloadable PDF evaluation reports for record keeping.

---

## How the System Works

### Input

The instructor provides:

- Subject name
- Exam question
- Maximum marks
- Model answer
- Student answer

Answers can be uploaded in multiple formats:

- PDF
- DOCX
- XLSX
- TXT

---

### Processing Workflow

1. Uploaded documents are converted into text using document extraction modules.

2. The extracted content is passed through a LangChain pipeline.

3. Gemini 2.5 Flash evaluates the student answer against the model answer using a structured grading prompt.

4. The system generates:

- Score
- Strengths
- Missing concepts
- Improvement feedback

---

### Output

The application generates:

- AI-assisted evaluation results
- Student feedback
- PDF grading reports
- Historical grading records

---

## Human Validation Approach

The AI model was used as an assistant rather than a replacement for manual evaluation.

To ensure accuracy:

- I manually reviewed approximately 10–12 assignments and compared AI-generated evaluations with my own grading.
- I refined prompts based on differences between AI feedback and manual assessment.
- After each evaluation, I reviewed the generated output before finalizing feedback shared with students.

This ensured that AI improved grading efficiency while maintaining academic fairness and instructor oversight.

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
-------

## Impact

The AI-assisted grading workflow significantly reduced repetitive grading effort.

Results:

- Evaluated approximately 24 assignments per student for a class of 55 students.
- Reduced weekly grading time from approximately 8–10 hours to around 2 hours.
- Maintained final human validation for accuracy and fairness.
- Improved consistency in evaluating open-ended responses.

The project allowed me to spend more time on academic projects and teaching responsibilities while maintaining grading quality.


