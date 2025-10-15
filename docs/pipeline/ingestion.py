

import os
import sys
from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


# -------------------------------
# Configuration
# -------------------------------
VECTOR_DB_PATH = './data/vector_db'
EMBEDDING_MODEL = 'sentence-transformers/all-MiniLM-L6-v2'

# Ensure the vector DB folder exists
os.makedirs(VECTOR_DB_PATH, exist_ok=True)


def load_pdf(file_path: str):
    """Load PDF and return list of documents."""
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    return docs


def split_docs(docs):
    """Split documents into smaller chunks."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    return splitter.split_documents(docs)


def build_vectorstore(docs):
    """Build and persist Chroma vector store."""
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vectordb = Chroma.from_documents(
        docs, embedding=embeddings, persist_directory=VECTOR_DB_PATH
    )
    print(f'[INFO] Vector store created at {VECTOR_DB_PATH}')
    return vectordb


def ingest(file_path: str):
    """Full ingestion pipeline: load PDF, split, store embeddings."""
    print(f'[INFO] Ingesting PDF: {file_path}')
    docs = load_pdf(file_path)
    chunks = split_docs(docs)
    build_vectorstore(chunks)
    print('[INFO] Ingestion complete!')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python ingestion.py <path_to_pdf>')
        sys.exit(1)
    ingest(sys.argv[1])
