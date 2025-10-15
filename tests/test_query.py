import pytest
from docs.pipeline import query

def test_safety_check():
    banned = query._safety_check("This hack is illegal")
    assert "hack" in banned
    assert "illegal" in banned

def test_ask_question_no_vectorstore(monkeypatch):
    monkeypatch.setattr(query, "vectorstore", None)
    result = query.ask_question("Hello")
    assert "Vectorstore missing" in result

def test_ask_question_no_llm(monkeypatch):
    monkeypatch.setattr(query, "llm", None)
    result = query.ask_question("Hello")
    assert "Groq model not initialized" in result

@pytest.mark.skip(reason="Requires real vectorstore and Groq API")
def test_ask_question_real():
    result = query.ask_question("What is renewable energy?")
    assert isinstance(result, str)
    assert result != ""
