import streamlit as st
import os
from docs.pipeline.ingestion import ingest
from docs.pipeline.query import ask_question

st.title("⚡ Renewable Energy RAG Assistant")

# ---------------------------
# PDF Upload & Ingestion
# ---------------------------
uploaded_file = st.file_uploader("📄 Upload PDF", type=["pdf"])

if uploaded_file:
    # Save temporarily
    temp_dir = "temp_uploads"
    os.makedirs(temp_dir, exist_ok=True)
    temp_path = os.path.join(temp_dir, uploaded_file.name)
    
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.success(f"PDF uploaded: {uploaded_file.name}")
    
    # Ingest PDF
    with st.spinner("📥 Ingesting PDF..."):
        try:
            ingest(temp_path)
            st.success("✅ PDF ingested successfully!")
        except Exception as e:
            st.error(f"❌ Error during ingestion: {e}")

# ---------------------------
# Question section
# ---------------------------
question = st.text_input("🔍 Ask a question:")

if st.button("Ask"):
    if not question.strip():
        st.warning("⚠️ Please enter a question.")
    else:
        with st.spinner("🔎 Generating answer..."):
            response = ask_question(question)
        st.markdown(f"**Answer:** {response}")


