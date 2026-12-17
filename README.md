# 📚 KnowBase-AI — Enterprise Knowledge Assistant

**An AI-powered document intelligence system built using Retrieval-Augmented Generation (RAG), enabling users to query multiple organizational documents and receive context-grounded answers with page-level source citations.**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red.svg)](https://streamlit.io/)
[![RAG](https://img.shields.io/badge/Architecture-RAG-purple.svg)](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)
[![FAISS](https://img.shields.io/badge/Vector%20Search-FAISS-green.svg)](https://github.com/facebookresearch/faiss)

## 🚀 Overview

KnowBase-AI is an intelligent document-based knowledge assistant designed to simplify information retrieval across multiple organizational documents.

Instead of manually searching through lengthy PDFs, users can upload multiple documents and ask natural-language questions. The system retrieves semantically relevant content, processes it using Google's Gemini LLM, and generates context-aware responses supported by document names and page-level citations.

The application uses a custom RAG pipeline combining Sentence Transformers, FAISS vector search, LangChain and Gemini.

## ✨ Features

- **Multiple PDF Uploads:** Upload and process multiple organizational PDF documents simultaneously.
- **Semantic Search:** Retrieve relevant document passages using Sentence Transformer embeddings and FAISS.
- **Context-Grounded Responses:** Generate answers using retrieved document content through Gemini.
- **Page-Level Citations:** Display source document names and page numbers for traceability.
- **Cross-Document Question Answering:** Retrieve and synthesize information from multiple uploaded documents.
- **Conversational Interface:** Ask follow-up questions through an interactive Streamlit chat interface.
- **Source Attribution:** Identify the documents supporting generated responses.
- **Knowledge Gap Handling:** Provide fallback responses when relevant information cannot be found in the retrieved context.

## 🏗️ System Architecture

```text
       Multiple PDF Documents
                 |
                 v
       Document Extraction
             (PyMuPDF)
                 |
                 v
        Text Preprocessing
            & Chunking
                 |
                 v
      Embedding Generation
     (Sentence Transformers)
                 |
                 v
         FAISS Vector Store
                 |
                 v
       Semantic Retrieval
                 |
                 v
      Retrieved Document
             Context
                 |
                 v
        Gemini LLM + RAG
             (LangChain)
                 |
                 v
       Context-Grounded
             Answers
                 |
                 v
       Page-Level Citations
                 |
                 v
        Streamlit Interface
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| RAG Framework | LangChain |
| Embedding Model | Sentence Transformers – `all-MiniLM-L6-v2` |
| Vector Database | FAISS |
| PDF Processing | PyMuPDF |
| Text Splitting | RecursiveCharacterTextSplitter |
| Environment Management | Python Virtual Environment |
| Deployment | Streamlit Community Cloud |

## 📂 Project Structure

```text
KnowBase-AI/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── rag_chain.py
│   ├── test_gemini.py
│   ├── test_ingestion.py
│   ├── test_retrieval.py
│   └── test_rag.py
│
└── data/
    └── sample_docs/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/indrayani-m/KnowBase-AI.git
cd KnowBase-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```powershell
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key through [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💡 How It Works

1. **Upload:** Users upload multiple PDF documents through the Streamlit interface.
2. **Extraction:** PyMuPDF extracts text from individual PDF pages while retaining document and page metadata.
3. **Chunking:** Extracted text is divided into overlapping chunks using LangChain's RecursiveCharacterTextSplitter.
4. **Embedding:** Sentence Transformers converts document chunks into numerical vector representations.
5. **Indexing:** FAISS builds a vector index to support efficient similarity-based retrieval.
6. **Retrieval:** Relevant document chunks are retrieved for the user's question.
7. **Generation:** Gemini generates a response using the retrieved context and grounding instructions.
8. **Citation:** Source document names and page numbers are displayed alongside the answer.

## 🧪 Example Use Cases

KnowBase-AI can support information retrieval across different organizational domains:

| Domain | Example Application |
|---|---|
| Human Resources | Query employee leave policies and benefits |
| Universities | Retrieve academic regulations and examination guidelines |
| Organizations | Search internal policies and administrative documents |
| Corporate Teams | Query standard operating procedures and documentation |

**Example query:**

"What are the differences in leave entitlements between teaching and non-teaching staff?"

KnowBase-AI retrieves relevant information from both policy documents and generates a consolidated response with source references.

## ☁️ Live Deployment

**Live Application:** [KnowBase-AI – Streamlit Demo](ADD_YOUR_STREAMLIT_APP_URL_HERE)

**GitHub Repository:** [indrayani-m/KnowBase-AI](https://github.com/indrayani-m/KnowBase-AI)

## 🔮 Future Enhancements

- Hybrid retrieval combining semantic search and keyword-based BM25 retrieval.
- Cross-encoder reranking for improved retrieval relevance.
- Persistent document storage and indexing.
- Intelligent policy comparison and document version tracking.
- Advanced document analytics and knowledge gap detection.
- Role-based access control for organizational users.
- Expanded document format support and OCR for scanned documents.
- Comprehensive RAG evaluation using retrieval and answer-quality metrics.

## 👩‍💻 Author

**Indrayani Mude**

Computer Engineering Student | AI/ML & Data Science Enthusiast

- GitHub: [@indrayani-m](https://github.com/indrayani-m)
- LinkedIn: [Add your LinkedIn profile](ADD_LINKEDIN_URL)

---

*KnowBase-AI — Transforming organizational documents into accessible, verifiable knowledge.*
