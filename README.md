# Website RAG Chatbot

A production-ready Retrieval-Augmented Generation (RAG) chatbot using FastAPI, Streamlit, LangChain, Qdrant, and Groq (LLaMa 3) to answer questions based on a WordPress website's content.

## Architecture

- **Backend**: FastAPI
- **Frontend**: Streamlit
- **AI Core**: LangChain, HuggingFace embeddings (`BAAI/bge-large-en-v1.5`), Groq LLM (`llama-3.3-70b-versatile`)
- **Database**: Qdrant (local)
- **Data Source**: WordPress REST API

## Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure you have your `.env` configured with the necessary keys (e.g., `GROQ_API_KEY`).

1. **Run Data Ingestion**
   Populate the local Qdrant database (stored in `data/qdrant_index`) with the WordPress content:
   ```bash
   python scripts/rebuild_index.py
   ```

2. **Start FastAPI Backend**
   ```bash
   uvicorn backend.api.main:app --reload --port 8000
   ```

3. **Start Streamlit Frontend**
   ```bash
   streamlit run frontend/app.py
   ```
