import fitz  # PyMuPDF
import re


class PDFPreprocessor:
    """
    Extracts and cleans text from PDF contracts.
    """

    @staticmethod
    def extract_text(pdf_path: str) -> str:
        document = fitz.open(pdf_path)

        pages = []

        for page in document:
            text = page.get_text("text")
            pages.append(text)

        document.close()

        return "\n".join(pages)

    @staticmethod
    def clean_text(text: str) -> str:
        # Remove multiple blank lines
        text = re.sub(r"\n{2,}", "\n", text)

        # Remove multiple spaces
        text = re.sub(r"[ \t]+", " ", text)

        # Remove repeated empty spaces
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    @classmethod
    def process_pdf(cls, pdf_path: str) -> str:
        raw_text = cls.extract_text(pdf_path)
        clean_text = cls.clean_text(raw_text)
        return clean_text