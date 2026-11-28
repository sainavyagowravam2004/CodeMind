
import os
import uuid

from pathlib import Path
from pypdf import PdfReader


UPLOAD_DIR = Path("uploads/resumes")


def extract_resume_text(file_path):
    reader = PdfReader(file_path)

    extracted_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

    return extracted_text


def save_resume_file(uploaded_file):
    if not uploaded_file.filename.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are allowed.")

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    unique_filename = f"{uuid.uuid4()}.pdf"

    file_path = UPLOAD_DIR / unique_filename

    with open(file_path, "wb") as file:
        file.write(uploaded_file.file.read())

    extracted_text = extract_resume_text(file_path)

    if not extracted_text.strip():
        os.remove(file_path)
        raise ValueError("No readable text found in the PDF.")

    return str(file_path), extracted_text
