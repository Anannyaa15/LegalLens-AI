import json
import os

from config import Config
from services.contract_analyzer import ContractAnalyzer
from utils.preprocess import PDFPreprocessor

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

print(f"\nAnalyzing: {pdfs[0]}\n")

text = PDFPreprocessor.process_pdf(pdf_path)

analyzer = ContractAnalyzer()

result = analyzer.analyze(text)

print(json.dumps(result, indent=4))