from PyPDF2 import PdfReader
def load_resume_from_pdf(file_path):
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
        return text
    except FileNotFoundError:
        print("❌ PDF file not found.")
        return ""
    except Exception as e:
        print("❌ Error reading PDF:", e)
        return ""
    
