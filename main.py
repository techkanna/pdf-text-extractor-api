from fastapi import FastAPI, File, UploadFile
import pdfplumber
import io

app = FastAPI()

@app.post("/extract-pdf")
async def extract_pdf(file: UploadFile = File(...)):
    pages = []
    try:
        # Read file bytes
        file_bytes = await file.read()
        # Open with pdfplumber
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages.append(text)
        return {"pages": pages}
    except Exception as e:
        return {"error": str(e)}
