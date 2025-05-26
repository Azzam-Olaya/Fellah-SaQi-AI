
import fitz
import pymupdf
from pathlib import Path


class PDFLoader:

    def load_pdf(self, file_path):

        pdf_path = Path(file_path)

        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        # document = fitz.open(pdf_path)
        document = pymupdf.open(pdf_path)

        pages = []

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text")

            pages.append({
                "page": page_number,
                "text": text,
                "source": pdf_path.name
            })

        document.close()

        return pages
