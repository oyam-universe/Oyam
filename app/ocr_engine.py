from paddleocr import PaddleOCR

# Initialize OCR Engine
ocr_engine = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
)

def extract_text(image_path: str):
    results = ocr_engine.predict(image_path)

    extracted_text = []

    for result in results:
        data = result.json

        if callable(data):
            data = data()

        if isinstance(data, dict):
            res = data.get("res", data)
            texts = res.get("rec_texts", [])
            extracted_text.extend(texts)

    return "\n".join(extracted_text)
