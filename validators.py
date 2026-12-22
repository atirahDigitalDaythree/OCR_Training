from datetime import date
import re

def validate_nric(value: str) -> dict:
    """Structural NRIC validation only; it does not verify identity or ownership."""
    digits = re.sub(r"[\s-]", "", value or "")
    if not re.fullmatch(r"\d{12}", digits):
        return {"valid": False, "reason": "Expected 12 digits."}
    yy, mm, dd = int(digits[:2]), int(digits[2:4]), int(digits[4:6])
    # NRIC century is ambiguous without external context. Validate month/day
    # against both plausible centuries and accept a structurally valid date.
    valid_date = False
    for century in (1900, 2000):
        try:
            date(century + yy, mm, dd)
            valid_date = True
        except ValueError:
            pass
    if not valid_date:
        return {"valid": False, "reason": "Birth-date portion is not a valid calendar date."}
    return {"valid": True, "reason": "12-digit structure and date portion are valid."}
