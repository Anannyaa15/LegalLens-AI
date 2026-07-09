from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel

import os
import shutil
import tempfile

from config import Config
from utils.preprocess import PDFPreprocessor
from services.contract_analyzer import ContractAnalyzer
from services.report_generator import ReportGenerator
from services.chat_service import ChatService
from services.semantic_search import SemanticSearch

app = FastAPI(
    title="LegalLens AI",
    version="2.0.0",
    description="AI Powered Legal Contract Analysis Platform"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

analyzer = ContractAnalyzer()
search_service = SemanticSearch()


class ChatRequest(BaseModel):
    question: str
    contract_text: str


class SearchRequest(BaseModel):
    query: str
    contract_text: str


@app.get("/")
def home():
    return {
        "application": "LegalLens AI",
        "version": "2.0.0",
        "status": "Running"
    }


@app.post("/analyze")
async def analyze_contract(file: UploadFile = File(...)):

    temp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")

    try:

        shutil.copyfileobj(file.file, temp_pdf)
        temp_pdf.close()

        contract_text = PDFPreprocessor.process_pdf(temp_pdf.name)

        analysis = analyzer.analyze(contract_text)

        return {
            "status": "success",
            "filename": file.filename,
            "analysis": analysis,
            "contract_text": contract_text
        }

    finally:

        if os.path.exists(temp_pdf.name):
            os.remove(temp_pdf.name)


@app.post("/chat")
def chat(request: ChatRequest):

    answer = ChatService().ask(
        request.question,
        request.contract_text
    )

    return {
        "answer": answer
    }


@app.post("/search")
def search(request: SearchRequest):

    return {

        "results":

        search_service.search(

            request.contract_text,

            request.query

        )

    }


@app.get("/generate-report")
def generate_report():

    path = ReportGenerator.generate_csv()

    return {

        "path": path

    }


@app.get("/download-report")
def download_report():

    csv_path = os.path.join(
        Config.OUTPUT_PATH,
        "contract_analysis.csv"
    )

    return FileResponse(
        csv_path,
        filename="contract_analysis.csv"
    )


@app.get("/health")
def health():

    return {

        "status": "healthy"

    }