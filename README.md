# NeuroOCR V33 — Starter Repository

A starter OCR web application using FastAPI, Tesseract, OpenCV-ready image processing architecture, and a lightweight browser UI.

## Important scope notice

This repository is a **starter implementation**, not the completed enterprise platform described in the NeuroOCR master specification. It includes upload handling, basic OCR for images/PDFs, heuristic profile classification, initial NRIC structural checks, JSON results, and exports. It does not yet implement complete MyKad/MyPR/passport/CIDB/SSM extraction, ICAO TD3 check-digit verification, calibrated confidence, multi-pass OCR reconciliation, batch jobs, user accounts, or production security certification.

Do not use this starter to make identity, financial, eligibility, or compliance decisions without human verification.

## Requirements

- Python 3.10+
- Tesseract OCR installed on the host
- Git

### Install Tesseract

- Windows: install Tesseract OCR and add its installation folder to PATH.
- Ubuntu/Debian: `sudo apt-get install tesseract-ocr`
- macOS: `brew install tesseract`

## Run locally

```bash
git clone <your-github-repository-url>
cd neuroocr-starter
python -m venv .venv
```

Windows:
```powershell
.venv\\Scripts\\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install and run:
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

## API

`POST /api/ocr?profile=auto`

Multipart form field: `file`

`GET /health`

## Tests

```bash
pytest -q
```

## GitHub upload

```bash
git init
git add .
git commit -m "Initial NeuroOCR V33 starter"
git branch -M main
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main
```

## Next engineering milestones

1. Add a profile registry with field schemas and profile-specific parsers.
2. Implement ICAO 9303 TD3 parsing and all check digits with test fixtures.
3. Add image quality metrics and adaptive preprocessing.
4. Add independent OCR passes and fail-closed conflict handling.
5. Add field-level evidence and calibrated confidence using labelled ground truth.
6. Add human review, audit trail, batch processing, and PDF page-level results.
7. Add security review, retention policy, authentication/authorization, rate limits, malware scanning, and deployment hardening.
8. Run regression tests against the original V32.2 test suite before replacing any existing code.

Never claim a universal OCR accuracy figure without a representative, independently labelled test dataset.
