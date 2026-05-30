import logging
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from ai.config import ai_config
from ai.rag.retriever import get_retriever
from ai.rag.prompts import QA_PROMPT

logger = logging.getLogger(__name__)

# Initialize LLM globally to prevent re-initialization on every request
llm = ChatGroq(
    model=ai_config.llm_model,
    api_key=ai_config.groq_api_key,
    temperature=0
)

def format_docs(docs) -> str:
    return "\n\n".join(f"Source URL: {doc.metadata.get('url', 'Unknown')}\nContent: {doc.page_content}" for doc in docs)

def answer_question(question: str) -> dict:
    logger.info(f"Answering question: {question}")
    
    retriever = get_retriever()
    
    # Retrieve documents
    docs = retriever.invoke(question)
    
    # Extract unique sources
    seen_urls = set()
    sources = []
    for doc in docs:
        url = doc.metadata.get("url", "Unknown")
        if url not in seen_urls:
            sources.append({
                "title": doc.metadata.get("title", "Unknown"),
                "url": url
            })
            seen_urls.add(url)
    
    # Create chain
    chain = (
        {"context": lambda x: format_docs(docs), "question": RunnablePassthrough()}
        | QA_PROMPT
        | llm
        | StrOutputParser()
    )
    
    answer = chain.invoke(question)
    
    return {
        "answer": answer,
        "sources": sources
    }
