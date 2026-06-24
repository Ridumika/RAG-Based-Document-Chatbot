import shutil

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from src.config import CHROMA_DIR, OLLAMA_BASE_URL, OLLAMA_EMBED_MODEL, TOP_K


def get_embeddings():
    """Ollama embedding model — turns text into vectors."""
    return OllamaEmbeddings(model=OLLAMA_EMBED_MODEL, base_url=OLLAMA_BASE_URL)


def get_vectorstore():
    """Local ChromaDB store with Ollama embeddings."""
    return Chroma(
        collection_name="rag_docs",
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DIR),
    )


def add_documents(chunks: list) -> int:
    """Embed chunks and save them to the vector store."""
    return len(get_vectorstore().add_documents(chunks))


def clear_index():
    """Delete all indexed documents."""
    shutil.rmtree(CHROMA_DIR, ignore_errors=True)
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)


def get_index_count() -> int:
    return get_vectorstore()._collection.count()


def retrieve(query: str, k: int = TOP_K) -> list:
    """Return the k most similar chunks for a question."""
    return get_vectorstore().similarity_search(query, k=k)
