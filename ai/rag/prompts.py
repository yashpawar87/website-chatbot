from langchain_core.prompts import PromptTemplate

QA_PROMPT_TEMPLATE = """You are a helpful website assistant.
Answer the user's question using only the provided context.
If the information is not available in the context, say that you don't know.
Always provide source URLs for your answers if possible.

Context:
{context}

Question: {question}

Answer:"""

QA_PROMPT = PromptTemplate(
    template=QA_PROMPT_TEMPLATE,
    input_variables=["context", "question"]
)
