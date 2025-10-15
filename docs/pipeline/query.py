import os
import logging
from typing import List
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# LangChain imports
from langchain.schema import HumanMessage
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

# Groq integration
from langchain_groq import ChatGroq

# ---------------------------
# Logging setup
# ---------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ---------------------------
# Configuration
# ---------------------------
VECTOR_DB_DIR = "./data/vector_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GROQ_MODEL = "llama-3.1-8b-instant"
TOP_K = 3
PROHIBITED_WORDS = {"hack", "illegal", "weapon"}

# ---------------------------
# Initialize embeddings + Chroma
# ---------------------------
try:
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vectorstore = Chroma(persist_directory=VECTOR_DB_DIR, embedding_function=embeddings)
    logger.info("✅ Vectorstore initialized successfully.")
except Exception as e:
    logger.exception("❌ Failed to initialize Chroma.")
    vectorstore = None

# ---------------------------
# Load GROQ_API_KEY from .env
# ---------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    logger.error("❌ GROQ_API_KEY missing! Check your .env file.")
    llm = None
else:
    try:
        llm = ChatGroq(api_key=GROQ_API_KEY, model=GROQ_MODEL)
        logger.info(f"✅ Groq LLM initialized with model: {GROQ_MODEL}")
    except Exception as e:
        logger.exception("❌ Failed to initialize Groq LLM.")
        llm = None

# ---------------------------
# Prompt Template
# ---------------------------
PROMPT_TEMPLATE = (
    "You are an assistant that only answers using the provided document context. "
    "If the answer cannot be found in the context, reply exactly: 'NOT_IN_DOCUMENT'.\n\n"
    "Context:\n{context}\n\nQuestion: {question}\nAnswer:"
)

# ---------------------------
# Safety check function
# ---------------------------
def _safety_check(question: str) -> List[str]:
    q_lower = question.lower()
    return [w for w in PROHIBITED_WORDS if w in q_lower]

# ---------------------------
# Main query function
# ---------------------------
def ask_question(question: str) -> str:
    if llm is None:
        return "ERROR: Groq model not initialized. Please check your GROQ_API_KEY."

    banned = _safety_check(question)
    if banned:
        return f"PROHIBITED: disallowed words found ({', '.join(banned)})"

    if vectorstore is None:
        return "ERROR: Vectorstore missing. Run ingestion first."

    try:
        docs = vectorstore.similarity_search(question, k=TOP_K)
        if not docs:
            return "NOT_IN_DOCUMENT"

        context_text = "\n\n---\n\n".join([d.page_content for d in docs])
        prompt = PROMPT_TEMPLATE.format(context=context_text, question=question)

        response = llm([HumanMessage(content=prompt)])
        if not response:
            return "ERROR: No response from LLM."

        # response is an AIMessage object, not a list
        if hasattr(response, "content"):
            ans = response.content.strip()
        else:
            ans = str(response).strip()

        if ans.upper() == "NOT_IN_DOCUMENT":
            return "NOT_IN_DOCUMENT"

        return ans

    except Exception as e:
        logger.exception("Error during Groq call.")
        return f"ERROR: {str(e)}"
