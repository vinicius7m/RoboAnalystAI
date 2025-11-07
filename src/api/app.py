from fastapi import FastAPI, UploadFile, File, HTTPException
from loguru import logger
import pdfplumber
import os
from src.parser.financial_parser import extract_financial_data


app = FastAPI(title="RoboAnalystAI", version="1.0")

UPLOAD_DIR = "data/input"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extrai texto de um PDF simples com pdfplumber."""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
    except Exception as e:
        logger.error(f"Erro ao processar PDF: {e}")
        raise HTTPException(status_code=500, detail="Erro ao ler o PDF.")
    return text.strip()

@app.post("/upload/")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="O arquivo precisa ser um PDF.")

    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    logger.info(f"Arquivo recebido: {file.filename}")
    extracted_text = extract_text_from_pdf(file_path)
    logger.success("Texto extraído com sucesso!")

    financial_data = extract_financial_data(extracted_text)

    return {
        "filename": file.filename,
        "char_count": len(extracted_text),
        "indicators": financial_data
    }
