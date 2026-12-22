import re

PROFILES = {
    "malaysia_mykad": ["mykad", "kad pengenalan", "warganegara"],
    "malaysia_mypr": ["mypr", "permanent resident"],
    "malaysia_passport": ["malaysia", "passport", "pasport"],
    "international_td3_passport": ["passport", "p<"],
    "malaysia_driving_licence": ["lesen memandu", "driving licence", "driving license"],
    "cidb_certificate": ["cidb", "ppk", "spkk", "stb"],
    "ssm_document": ["suruhanjaya syarikat malaysia", "ssm", "maklumat perniagaan"],
    "invoice_receipt": ["invoice", "receipt", "subtotal", "jumlah"],
    "form_application": ["application", "permohonan", "borang"],
    "general_document": []
}

def classify_document(text: str):
    sample = (text or "").lower()
    scores = []
    for profile, keywords in PROFILES.items():
        score = sum(1 for word in keywords if word in sample)
        if score:
            scores.append((profile, score))
    scores.sort(key=lambda x: x[1], reverse=True)
    if not scores:
        return "general_document", 0.0, []
    top = scores[0][1]
    # This is a heuristic ranking, not a calibrated probability.
    confidence = min(0.95, 0.45 + top * 0.12)
    alternatives = [{"document_type": p, "keyword_score": s} for p, s in scores[1:4]]
    return scores[0][0], round(confidence, 2), alternatives

def extract_fields(text: str, profile: str):
    result = {"raw_text": text}
    if profile in {"malaysia_mykad", "malaysia_mypr", "malaysia_driving_licence"}:
        candidates = re.findall(r"(?<!\d)(?:\d{6}[- ]?\d{2}[- ]?\d{4}|\d{12})(?!\d)", text)
        result["identity_number"] = candidates[0] if len(candidates) == 1 else None
        if len(candidates) > 1:
            result["identity_number_status"] = "REVIEW_REQUIRED"
    if profile in {"malaysia_passport", "international_td3_passport"}:
        lines = [line.strip().replace(" ", "") for line in text.splitlines() if "<" in line]
        result["mrz_candidates"] = lines
        result["mrz_status"] = "REVIEW_REQUIRED" if lines else "NOT_DETECTED"
    return result
