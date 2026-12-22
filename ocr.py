from pathlib import Path
import io

def extract_text(path: str, content_type: str) -> str:
    try:
        import pytesseract
        from PIL import Image, ImageOps, ImageEnhance, ImageFilter
    except ImportError as exc:
        raise RuntimeError("OCR dependencies are missing. Install requirements.txt.") from exc

    if content_type == "application/pdf":
        try:
            import fitz
            doc = fitz.open(path)
            pages = []
            for page in doc:
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                image = Image.open(io.BytesIO(pix.tobytes("png")))
                pages.append(pytesseract.image_to_string(image, config="--psm 3"))
            return "\n\n".join(pages)
        except Exception as exc:
            raise RuntimeError("PDF processing failed. The PDF may be damaged or encrypted.") from exc

    try:
        image = Image.open(path)
        image = ImageOps.exif_transpose(image).convert("RGB")
        # Mild enhancement only; preserve the original reading as much as possible.
        image = ImageOps.grayscale(image)
        image = ImageEnhance.Contrast(image).enhance(1.25)
        return pytesseract.image_to_string(image, config="--psm 3")
    except Exception as exc:
        raise RuntimeError("Image OCR failed. Ensure Tesseract OCR is installed.") from exc
