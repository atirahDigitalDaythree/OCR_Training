from app.validators import validate_nric

def test_valid_shape_and_date():
    assert validate_nric("900101-14-5678")["valid"] is True

def test_invalid_date():
    assert validate_nric("901332145678")["valid"] is False

def test_wrong_length():
    assert validate_nric("12345")["valid"] is False
