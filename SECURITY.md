# Security notes

- Uploaded file size and MIME type are checked by the API, but MIME checks alone are not sufficient for production.
- Temporary uploads are deleted after processing.
- Do not log raw OCR text or identity values.
- Add authentication, authorization, rate limiting, malware scanning, strict file signature validation, secure headers, and a documented retention policy before production deployment.
- Keep provider secrets on the server; never commit `.env`.
- Use HTTPS in deployed environments.
- Perform a privacy and legal review before processing Malaysian identity documents or other sensitive personal data.
