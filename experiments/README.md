Semantic Search Module for AI Research Assistant
Project Overview

Universities generate large volumes of academic content such as course outlines, lecture notes, policies, research guidelines, and FAQs. Students often struggle to retrieve relevant information efficiently using traditional keyword-based search methods.

This project implements Phase 1 of an AI Research Assistant: a semantic search–based memory system. The system allows users to upload academic documents, generate semantic embeddings, store them in a vector database, and retrieve the most relevant documents based on meaning rather than keywords.

The implementation uses LangChain, Hugging Face embedding models, and FAISS/Chroma vector databases, along with a GUI-based interface for ease of use.

Features

GUI-based document upload (no hard-coded datasets)

Support for multiple academic text documents (minimum 10)

Selection of Hugging Face embedding models

Support for FAISS and Chroma vector stores

Semantic similarity-based document retrieval

Adjustable Top-K retrieval

Clear relevance-ordered results

Project Structure
hw1-phase-1-semantic-search-module
│
├── app/
│   ├── __init__.py
│   ├── main.py          # Application entry point
│   ├── gui.py           # GUI implementation
│   ├── config.py        # Embedding and vector store configuration
│
├── data/
│   └── README.md        # Dataset description
│
├── embeddings/
│   └── README.md        # Embedding model analysis
│
├── experiments/
│   └── report/
│       ├── README.md
│       └── report_template.md
│
├── requirements.txt
├── README.md
└── HW1_Phase1_AgenticAI.pdf

Technologies Used

Python 3.9 – 3.11

LangChain

Hugging Face Sentence Transformers

FAISS

ChromaDB

Tkinter (GUI)

Installation
1. Clone the repository
git clone <repository-url>
cd hw1-phase-1-semantic-search-module

2. Create and activate a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies
pip install -r requirements.txt

Running the Application

Run the application from the project root using:

python -m app.main


This will launch the graphical user interface.

How to Use

Click Upload Documents and select at least 10 .txt files.

Verify the dataset information displayed in the GUI.

Select a Hugging Face embedding model from the dropdown.

Choose a vector database (FAISS or Chroma).

Click Create Vector Store to generate embeddings.

Enter a natural language query in the query box.

Set the number of top results (Top-K).

Click Search to retrieve semantically relevant documents.

Example Queries

What happens if a student plagiarizes?

Explain the attention mechanism in transformers

What is the minimum attendance required?

What are the grading criteria for the course?

Evaluation and Observations

Semantic search retrieves relevant documents even when exact keywords are not present.

MPNet embeddings produce higher-quality semantic matches compared to MiniLM.

FAISS provides faster retrieval, while Chroma offers better flexibility and metadata handling.

The system performs well on both policy-related and technical academic queries.

Detailed evaluation and analysis are provided in the experiments/report directory.

Limitations

Only .txt documents are supported in Phase 1

No answer generation (retrieval-only system)

No persistent vector storage across sessions
