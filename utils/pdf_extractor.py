
from PyPDF2 import PdfReader
def extract_text_from_pdf(pdf_file):
    try:
        reader = PdfReader(pdf_file)
        if len(reader.pages) == 0:
            raise ValueError("The uploaded PDF contains no pages.")
        extracted_text = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                extracted_text.append(text)
        full_text = "\n".join(extracted_text).strip()
        if not full_text:
            raise ValueError(
                "No readable text found in the PDF. "
                "The PDF may contain scanned images."
            )
        return full_text
    except Exception as e:
        raise ValueError(f"PDF extraction failed: {e}") from e
