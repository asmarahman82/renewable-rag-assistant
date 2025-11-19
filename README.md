Renewable Energy RAG Assistant
Empowering sustainable insights with AI-driven document understanding


Overview

The **Renewable Energy RAG Assistant** is an intelligent question-answering system that uses **Retrieval-Augmented Generation (RAG)** to provide accurate, document-grounded responses about renewable energy.

It allows users to **upload technical PDFs** (research papers, reports, or policies), automatically **index and embed the text**, and then **query the document interactively** through a clean **Streamlit interface** — powered by **Groq LLM** and **LangChain**.



Key Features

**PDF Upload & Ingestion** — Extracts, chunks, and embeds renewable energy documents.  
**Vector Search with ChromaDB** — Efficient semantic retrieval of context.  
**Groq LLM Querying** — Delivers fast and grounded responses using *llama-3.1-8b-instant*.  
**Guardrails / Safety Checks** — Detects unsafe or out-of-scope queries.  
**Fallback Responses** — Returns “NOT_IN_DOCUMENT” if the answer isn’t in the provided file.  
**Streamlit UI** — Simple, interactive web interface for real-time Q&A.  
**Unit Tests** — Includes `pytest`-based testing for ingestion, querying, and utility modules.


Create and set virtual enviroment:
python -m venv venv
venv\Scripts\activate      # on Windows
# or
source venv/bin/activate   # on macOS / Linux


Install Dependencies:
pip install -r requirements.txt


Create a .env File:
Inside the project root, create a file named .env and add your Groq API key:
GROQ_API_KEY=your_groq_api_key_here


Run the Streamlit App:
streamlit run app.py


Test Your Setup:
pytest tests/ -v


How It Works:
Ingestion Stage
The user uploads a PDF document.
The text is split into chunks and embedded using HuggingFace sentence-transformers.
Embeddings are stored in ChromaDB.
Query Stage
The user asks a question in Streamlit.
The app retrieves the most relevant chunks from ChromaDB.
These are passed to Groq LLM, which generates a concise, context-aware answer.
If the content isn’t found → returns "NOT_IN_DOCUMENT".

# License:

This project is distributed under the MIT License, allowing commercial and academic use.