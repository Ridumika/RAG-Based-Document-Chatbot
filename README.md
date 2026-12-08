# RAG-Based Document Chatbot

A Python-based document question-answering application that uses Retrieval-Augmented Generation (RAG) to answer questions from uploaded PDF files.

## Overview

This project allows users to upload PDF documents and interact with their content through natural language questions. It retrieves relevant information from documents and uses an LLM to generate context-aware responses.

## Technologies Used

- **Python** – Core programming language
- **Streamlit** – User interface
- **LangChain** – RAG pipeline integration
- **Ollama** – Local language model
- **ChromaDB** – Vector database
- **NLP** – Text processing and semantic retrieval

## Key Features

- Upload PDF documents.
- Extract and split document text into chunks.
- Generate vector embeddings.
- Retrieve relevant document content using similarity search.
- Generate answers using retrieved context.
- Interact with documents through a simple chatbot interface.

## Project Structure

```text
RAG-Based-Document-Chatbot/
│
├── app.py
├── rag_demo.ipynb
├── requirements.txt
├── data/
│   └── sample_docs/
├── scripts/
├── src/
│   ├── config.py
│   ├── ingest.py
│   ├── retrieval.py
│   ├── generation.py
│   └── rag.py
│
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ridumika/RAG-Based-Document-Chatbot.git
cd RAG-Based-Document-Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Ollama

Install Ollama and download the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## How It Works

1. **Document Upload:** Upload a PDF file.
2. **Text Extraction:** Extract text and divide it into smaller chunks.
3. **Embeddings:** Convert text chunks into vector representations.
4. **Retrieval:** Find relevant chunks based on the user's question.
5. **Generation:** Pass retrieved context to the language model.
6. **Response:** Generate an answer based on the document content.

## RAG Architecture

```mermaid
flowchart TD
    A[Upload PDF] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Vector Embeddings]
    D --> E[ChromaDB]
    F[User Question] --> G[Similarity Search]
    E --> G
    G --> H[Relevant Context]
    H --> I[Ollama LLM]
    I --> J[Generated Answer]
```

## Learning Outcomes

- Understanding Retrieval-Augmented Generation.
- Working with document processing and text chunking.
- Understanding vector embeddings and semantic search.
- Integrating LLMs with Python applications.
- Building interactive applications using Streamlit.
