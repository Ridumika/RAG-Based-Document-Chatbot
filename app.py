import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.config import UPLOAD_DIR
from src.ingest import load_pdf
from src.rag import ask
from src.retrieval import add_documents, clear_index, get_index_count

st.set_page_config(page_title="RAG Demo", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "indexed_files" not in st.session_state:
    st.session_state.indexed_files = []

# --- Sidebar: upload & index PDFs ---
with st.sidebar:
    st.title("Documents")
    uploaded = st.file_uploader("Upload PDF", type=["pdf"])

    if st.button("Index PDF", use_container_width=True):
        if not uploaded:
            st.warning("Select a PDF first.")
        else:
            try:
                path = UPLOAD_DIR / uploaded.name
                path.write_bytes(uploaded.getvalue())
                chunks = load_pdf(path)
                if not chunks:
                    st.warning("No text found in this PDF.")
                else:
                    add_documents(chunks)
                    if uploaded.name not in st.session_state.indexed_files:
                        st.session_state.indexed_files.append(uploaded.name)
                    st.success(f"Indexed {len(chunks)} chunks")
                    st.rerun()
            except Exception as exc:
                st.error(str(exc))

    st.metric("Chunks in index", get_index_count())
    if st.session_state.indexed_files:
        st.caption("Files: " + ", ".join(st.session_state.indexed_files))

    if st.button("Clear index", use_container_width=True):
        clear_index()
        st.session_state.indexed_files = []
        st.session_state.messages = []
        st.rerun()

# --- Main: Q&A chat ---
st.title("Ask your documents")
st.caption("Upload a PDF in the sidebar, index it, then ask a question.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant":
            n = msg.get("chunks_retrieved", 0)
            st.caption(f"Retrieved {n} chunk(s)")
            for i, src in enumerate(msg.get("sources", []), 1):
                with st.expander(f"Source {i} — page {src.get('page', '?')}"):
                    st.text(src.get("text", ""))

if question := st.chat_input("Ask a question about your documents..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = ask(question)
                st.markdown(result["answer"])
                n = len(result["sources"])
                st.caption(f"Retrieved {n} chunk(s)")

                source_data = []
                for doc in result["sources"]:
                    source_data.append({
                        "page": doc.metadata.get("page", "?"),
                        "text": doc.page_content,
                    })
                    with st.expander(f"Source — page {doc.metadata.get('page', '?')}"):
                        st.text(doc.page_content)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "chunks_retrieved": n,
                    "sources": source_data,
                })
            except Exception as exc:
                st.error(str(exc))
