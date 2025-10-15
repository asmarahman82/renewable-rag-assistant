import re

def clean_text(text: str) -> str:
    """
    Simple text cleaning function.
    Removes extra spaces, newlines, and special characters.
    """
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    text = text.strip()
    return text
