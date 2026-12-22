# OCR architecture

Current request path:

Upload -> MIME/size checks -> temporary file -> image/PDF OCR -> heuristic classification -> basic profile extraction -> structural validation -> JSON response -> browser review/export.

The current classifier is keyword-based and its score is not a probability. The current OCR implementation uses a single Tesseract pass. The NRIC validator checks only 12-digit shape and calendar-valid date portion; it does not establish identity or validate the serial segment.

Future target:

Normalisation -> quality analysis -> orientation/deskew -> classification -> primary OCR -> focused OCR -> secondary OCR -> profile parser -> deterministic validators -> conflict reconciliation -> evidence/confidence -> human review -> export.
