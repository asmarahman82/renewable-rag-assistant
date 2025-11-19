import pytest
from unittest.mock import patch, MagicMock
from docs.pipeline import ingestion

@pytest.fixture
def mock_docs():
    class Doc:
        def __init__(self, text):
            self.page_content = text
    return [Doc("Test content")]

def test_load_pdf(mock_docs):
    with patch("docs.pipeline.ingestion.PyPDFLoader") as MockLoader:
        MockLoader.return_value.load.return_value = mock_docs
        docs = ingestion.load_pdf("fake_path.pdf")
        assert len(docs) == 1
        assert docs[0].page_content == "Test content"
