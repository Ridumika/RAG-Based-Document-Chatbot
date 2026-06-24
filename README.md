# Simple RAG Demo

A minimal Retrieval-Augmented Generation pipeline for students. Built with **LangChain**, **Streamlit**, and **Ollama**.

Repo: [github.com/varunchach/simple-rag-demo](https://github.com/varunchach/simple-rag-demo)

## What you learn

1. **Chunking** — split a PDF into small text pieces
2. **Embeddings** — convert text to vectors
3. **Retrieval** — find relevant chunks for a question
4. **Generation** — inject context into a prompt and get an answer

## Project layout

```
├── app.py                  # Streamlit UI
├── rag_demo.ipynb          # Step-by-step notebook (run this in class)
├── run.sh                  # Start the Streamlit app
├── data/sample_docs/       # Sample PDF for demos
├── scripts/                # PDF generator script
└── src/
    ├── config.py           # Settings
    ├── ingest.py           # PDF → chunks
    ├── retrieval.py        # Embeddings + ChromaDB
    ├── generation.py       # Prompt + LLM
    └── rag.py              # Full pipeline
```

## Setup

```bash
git clone https://github.com/varunchach/simple-rag-demo.git
cd simple-rag-demo
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Pull Ollama models
ollama pull llama3.2
ollama pull nomic-embed-text
```

## Run the notebook (classroom demo)

```bash
jupyter notebook rag_demo.ipynb
```

Run cells top to bottom. Each cell shows one step of the pipeline with printed output.

## Run the Streamlit app

```bash
./run.sh
```

Open **http://127.0.0.1:8501**

### Demo flow for students

1. Ask a question **before** indexing → "Retrieved 0 chunks", vague answer
2. Upload `data/sample_docs/nexora_handbook.pdf` → click **Index PDF**
3. Ask the same question → answer uses document context

### Sample questions

- Who founded Nexora Technologies?
- What is Project Starling?
- How many employees does Nexora have?

## Architecture

```mermaid
flowchart LR
    PDF[PDF] --> Chunk[Chunking]
    Chunk --> Embed[Embeddings]
    Embed --> Chroma[(ChromaDB)]
    Q[Question] --> Retrieve[Similarity Search]
    Chroma --> Retrieve
    Retrieve --> Prompt[Prompt + Context]
    Prompt --> LLM[Ollama LLM]
    LLM --> Answer[Answer]
```

## Configuration

| Setting | Default | File |
|---------|---------|------|
| LLM | llama3.2 | `.env` or `src/config.py` |
| Embeddings | nomic-embed-text | `.env` or `src/config.py` |
| Chunk size | 500 chars | `src/config.py` |
| Top-K chunks | 3 | `src/config.py` |

## LangSmith (optional)

Copy `.env.example` to `.env` and add your LangSmith API key to trace LLM calls.
