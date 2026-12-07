
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.ocr_engine import extract_text
import tempfile
import os

app = FastAPI(
    title="OYAM OCR API",
    description="Online OCR powered by PaddleOCR",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "OYAM OCR",
        "status": "online",
        "version": "1.0.0"
    }

@app.post("/ocr")
async def image_to_text(file: UploadFile = File(...)):

    allowed = [".jpg", ".jpeg", ".png", ".bmp", ".webp"]
    suffix = os.path.splitext(file.filename or "")[1].lower()

    if suffix not in allowed:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format"
        )

    content = await file.read()

    if not content or len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Empty file or file exceeds 10 MB"
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=suffix
        ) as temp:
            temp.write(content)
            temp_path = temp.name

        text = extract_text(temp_path)

        return {
            "success": True,
            "filename": file.filename,
            "text": text
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="OCR processing failed"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
