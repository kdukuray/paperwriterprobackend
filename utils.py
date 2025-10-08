from pypdf import PdfReader
from pprint import pprint
import os

def extract_text_from_file(file: any):
    pass

def read_pdf_text(pdf_path: str) -> str:
    pdf = PdfReader(stream=pdf_path)
    pdf_text = ""
    for page in pdf.pages:
        pdf_text += page.extract_text(extraction_mode="layout", layout_mode_space_vertically=False)
    return pdf_text

def get_pdf_page_count(pdf_path: str) -> int:
    pdf = PdfReader(stream=pdf_path)
    return pdf.get_num_pages()

def get_file_size(file_path: str) -> int:
    return os.path.getsize(file_path)

