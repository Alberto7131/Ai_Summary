def validate_text(text):
    if not isinstance(text, str) or len(text.strip()) < 10:
        raise ValueError("Document text is too short")
    return True
