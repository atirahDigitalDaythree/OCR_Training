# Deployment

For local development, use the commands in README.md.

For production, deploy the FastAPI backend to a host that supports Python and Tesseract binaries. A static-only host is not sufficient for OCR processing. Configure HTTPS, request limits, worker/concurrency limits, health monitoring, secret management, and temporary-file cleanup. Validate the target platform's support for native Tesseract and PDF dependencies before choosing serverless hosting.
