import pymupdf
from docx import Document
from io import BytesIO


def extract_text(uploaded_file):

    filename = uploaded_file.name.lower()
    file_content = uploaded_file.read()

    text = ""

    if filename.endswith(".pdf"):

        pdf = pymupdf.open(
        stream=file_content,
        filetype="pdf"
        )

        for page in pdf:
            text += page.get_text()

        pdf.close()

    elif filename.endswith(".docx"):

        doc = Document(BytesIO(file_content))

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

    else:
        raise ValueError("Unsupported file format")

    return text