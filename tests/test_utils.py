import pytest
import re
import docs.pipeline.utils as utils  # adjust import path if different

# -----------------------------
# Test clean_text
# -----------------------------
def test_clean_text():
    if hasattr(utils, "clean_text"):
        text = "Hello! This is a test. 123"
        cleaned = utils.clean_text(text)
        assert isinstance(cleaned, str)
        # punctuation should be removed
        assert "!" not in cleaned
        assert "." not in cleaned
        assert cleaned == "Hello This is a test 123"

# -----------------------------
# Test extract_keywords (mock)
# -----------------------------
@pytest.mark.skip(reason="extract_keywords function not implemented yet")
def test_extract_keywords():
    text = "Renewable energy sources include solar, wind, and hydro power."
    keywords = utils.extract_keywords(text)
    assert isinstance(keywords, list)
    assert "solar" in keywords or "wind" in keywords

# -----------------------------
# Test format_vector (mock)
# -----------------------------
@pytest.mark.skip(reason="format_vector function not implemented yet")
def test_format_vector():
    vec = [1, 2, 3]
    formatted = utils.format_vector(vec)
    assert isinstance(formatted, list)
    assert formatted == vec  # simple pass-through test

# -----------------------------
# Test safety check words
# -----------------------------
@pytest.mark.skip(reason="_safety_check_words function not implemented yet")
def test_safety_check_words():
    question = "Is this illegal hack safe?"
    banned_words = utils._safety_check_words(question)
    assert "hack" in banned_words
    assert "illegal" in banned_words
