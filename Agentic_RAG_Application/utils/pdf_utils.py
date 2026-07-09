import os
from PyPDF2 import PdfReader

def extract_text_from_pdf(file_path):
    if not os.path.exists(file_path):
        print(f"[ERROR] File does not exist: {file_path}")
        return ""

    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        print(f"[ERROR] Failed to read {file_path}: {e}")
    return text
