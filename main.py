from pathlib import Path
from tempfile import NamedTemporaryFile
from time import perf_counter
from uuid import uuid4
import os

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.ocr import extract_text
from app.profiles import classify_document, extract_fields
from app.validators import validate_nric

MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "10"))
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp", "application/pdf"}

app = FastAPI(title="NeuroOCR API", version="33.0.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", response_class=HTMLResponse)
def home():
    return Path("app/static/index.html").read_text(encoding="utf-8")


@app.get("/health")
def health():
    return {"status": "ok", "service": "NeuroOCR", "version": "33.0.0"}


@app.post("/api/ocr")
async def run_ocr(file: UploadFile = File(...), profile: str = "auto"):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(415, "Unsupported file type. Upload JPG, PNG, WEBP or PDF.")
    data = await file.read()
    if not data:
        raise HTTPException(400, "The uploaded file is empty.")
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"File exceeds the {MAX_UPLOAD_MB} MB limit.")

    started = perf_counter()
    suffix = Path(file.filename or "upload").suffix.lower()
    tmp_path = None
    try:
        with NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(data)
            tmp_path = tmp.name
        text = extract_text(tmp_path, file.content_type)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc))
    except Exception:
        raise HTTPException(422, "The file could not be processed. Check that it is a valid image or PDF.")
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)

    detected, class_confidence, alternatives = classify_document(text)
    selected = detected if profile == "auto" else profile
    fields = extract_fields(text, selected)
    validation = {"passed": True, "warnings": [], "errors": []}
    review_fields = []

    if selected in {"malaysia_mykad", "malaysia_mypr", "malaysia_driving_licence"}:
        nric = fields.get("identity_number")
        if nric:
            check = validate_nric(nric)
            fields["identity_number_validation"] = check
            if not check["valid"]:
                review_fields.append("identity_number")
                validation["warnings"].append("Identity number failed structural validation.")
        else:
            review_fields.append("identity_number")

    if not text.strip():
        review_fields.append("document_text")
        validation["warnings"].append("No readable text was detected.")

    elapsed = round((perf_counter() - started) * 1000)
    return {
        "success": True,
        "request_id": str(uuid4()),
        "document_type": selected,
        "auto_detected_type": detected,
        "classification_confidence": class_confidence,
        "alternative_candidates": alternatives,
        "processing_time_ms": elapsed,
        "fields": fields,
        "full_transcription": text,
        "validation": validation,
        "review_required": bool(review_fields),
        "review_fields": sorted(set(review_fields)),
        "notice": "Confidence is not a measured probability of correctness. Verify extracted values against the source document."
    }
