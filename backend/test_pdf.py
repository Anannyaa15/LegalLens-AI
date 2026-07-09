import os

from config import Config
from utils.preprocess import PDFPreprocessor

# Get first PDF
pdfs = sorted(
    [
        file
        for file in os.listdir(Config.CONTRACTS_PATH)
        if file.endswith(".pdf")
    ]
)

pdf_path = os.path.join(
    Config.CONTRACTS_PATH,
    pdfs[0]
)

text = PDFPreprocessor.process_pdf(pdf_path)

print("=" * 60)
print("PDF NAME")
print("=" * 60)
print(pdfs[0])

print("\n")

print("=" * 60)
print("FIRST 2000 CHARACTERS")
print("=" * 60)

print(text[:2000])