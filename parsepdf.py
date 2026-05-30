import PyPDF2

def parse_pdf(file)->str:
    """This is a function to parse the pdf file and return the text"""
    print(f"Parsing PDF file: {file.name}")

    try:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text.strip()
    except Exception as e:
        return f"Error: {e}"