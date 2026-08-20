import pymupdf
from pydantic import type_adapter
from fastapi import FastAPI, File, UploadFile, HTTPException
import fitz

app = FastAPI(title = "Document Intelligence API")

@app.get("/")
def root_root():
    return{
        "message" : "Welcome to the document intelligence API"
    }
@app.post("/upload/")
async def upload_pdf(file : UploadFile = File(...)):

    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code = 400,
            detail = "ONLY PDF FILES ALLOWED!"
        )
    
    file_bytes = await file.read()

    try:
        pdf_document = fitz.open(stream=file_bytes, filetype="pdf")
        extracted_pages = []

        for page_num in range(len(pdf_document)):
            page =  pdf_document.load_page(page_num)
            text = page.get_text("text").strip()

            if (text):
                extracted_pages.append({
                    "page":page_num+1,
                    "content":text
                })
        return {
            "filename": file.filename,
            "total_pages": len(pdf_document),
            "extracted_pages_count": len(extracted_pages),
            "message": "PDF successfully processed!"
        }

    except Exception as e:
        raise HTTPException(status_code = 500, detail = f"ERROR PROCESSING PDF : {str(e)}")