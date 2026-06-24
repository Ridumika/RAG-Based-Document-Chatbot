from langchain_ollama import ChatOllama

from src.config import OLLAMA_BASE_URL, OLLAMA_MODEL

# Prompt template: LLM must answer from retrieved context only
RAG_PROMPT = """Answer the question using only the context below.
If the context does not contain the answer, say "I don't know based on the provided documents."

Context:
{context}

Question: {question}

Answer:"""


def get_llm():
    return ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, temperature=0)


def format_context(docs: list) -> str:
    """Join retrieved chunks into one string for the prompt."""
    if not docs:
        return "(no documents retrieved)"
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def generate(question: str, context: str) -> str:
    """Send question + context to the LLM and return the answer."""
    prompt = RAG_PROMPT.format(context=context, question=question)
    return get_llm().invoke(prompt).content
