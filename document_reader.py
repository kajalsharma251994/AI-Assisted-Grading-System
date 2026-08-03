import fitz
import pandas as pd
from docx import Document



def extract_text(file):

    filename=file.name


    if filename.endswith(".pdf"):

        doc=fitz.open(
            stream=file.read(),
            filetype="pdf"
        )

        text=""

        for page in doc:
            text += page.get_text()

        return text



    elif filename.endswith(".docx"):

        doc=Document(file)

        text=""

        for para in doc.paragraphs:
            text+=para.text


        return text



    elif filename.endswith(".xlsx"):

        df=pd.read_excel(file)

        return df.to_string()



    elif filename.endswith(".txt"):

        return file.read().decode(
            "utf-8"
        )


    return ""