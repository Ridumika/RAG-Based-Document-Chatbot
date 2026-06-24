from src.generation import format_context, generate
from src.retrieval import retrieve


def ask(question: str, k: int = 3) -> dict:
    """Full RAG pipeline: retrieve → inject context → generate answer."""
    docs = retrieve(question, k=k)
    context = format_context(docs)
    answer = generate(question, context)
    return {"answer": answer, "sources": docs, "context": context}
