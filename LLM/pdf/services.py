import os 
import pdfplumber

from sqlalchemy.orm import Session
from .models import PDFModel

def save_pdf(file):
    upload_folder = "uploads"
    file_path = os.path.join(upload_folder, file.filename)
    with open(file_path, "wb") as pdf_file:
        pdf_file.write(file.file.read())
    return file_path


def extract_text(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text

def generate_summary(text):
    sentences = text.split(".")
    summary = ".".join(sentences[:3])
    return summary.strip()+"."

def save_pdf_data(db: Session, filename : str, extracted_text:str, summary: str):
    pdf = PDFModel(
        filename = filename,
        extracted_text = extracted_text,
        summary = summary 
    )
    db.add(pdf)
    db.commit()
    db.refresh(pdf)
    return pdf
