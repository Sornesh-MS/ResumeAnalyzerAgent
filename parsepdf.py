import PyPDF2


def parse_pdf(file) -> str:
    try:
        reader = PyPDF2.PdfReader(file)
        if reader.is_encrypted:
            raise ValueError("The PDF is password-protected.")
        text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except Exception as exc:
        raise ValueError(f"Unable to read the PDF: {exc}") from exc

    if not text:
        raise ValueError("No readable text was found in the PDF.")
    return text