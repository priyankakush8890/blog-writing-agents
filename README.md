# 🚀 Multi-Agent AI Blog Writing System with Hybrid RAG

A production-grade **Multi-Agent AI Blog Writing System** built using **LangGraph**, **LangChain**, and **Hybrid Retrieval-Augmented Generation (Hybrid RAG)**. The system combines a local PDF knowledge base with live web search to generate accurate, context-aware, and well-structured technical blogs. It leverages **LangChain** for LLM orchestration, prompt engineering, document processing, retrieval pipelines, and structured outputs, while **LangGraph** coordinates multiple AI agents for planning, research, content generation, and AI-powered image generation.

---

# 🌟 Features

- 🤖 Multi-Agent workflow using LangGraph
- 🔗 LangChain-powered LLM orchestration and prompt engineering
- 📚 Hybrid RAG (Knowledge Base + Live Web Search)
- 📄 PDF Knowledge Base using LangChain Document Loaders
- ✂️ Recursive Character Text Splitting for document chunking
- 🔍 FAISS Vector Database with HuggingFace Sentence Transformer Embeddings
- 🌐 Tavily-powered Real-Time Web Research
- 📝 AI Blog Planning with Parallel Content Generation
- 🖼️ Automatic AI Image Planning and Generation
- 🏷️ Automatic Image Captions and Alt Text Generation
- 📑 Markdown Blog Generation with Source References
- 📌 Supports Closed Book, Open Book, and Hybrid Generation Modes
- 🖥️ Interactive Streamlit Interface
- 📊 Real-time Agent Execution Logs

---

# 🔥 Project Highlights

- Developed a production-grade **Multi-Agent AI system** using **LangGraph's Orchestrator–Worker architecture**.
- Built intelligent **LLM pipelines** using **LangChain** for prompt management, structured outputs, and retrieval workflows.
- Implemented **Hybrid Retrieval-Augmented Generation (Hybrid RAG)** by combining a local PDF knowledge base with real-time web search.
- Built a semantic search pipeline using **FAISS Vector Database** and **HuggingFace Sentence Transformer Embeddings**.
- Implemented **parallel worker agents** for efficient blog generation.
- Automatically generates **context-aware AI images**, captions, and embeds them into the final Markdown blog.
- Supports **Closed Book**, **Open Book**, and **Hybrid** blog generation modes.
- Produces publication-ready Markdown blogs with citations and AI-generated visuals.

---

# 🏗️ System Architecture

The project follows the **Orchestrator–Worker Design Pattern** using **LangGraph**.

```
                        User Topic
                             │
                             ▼
                        Router Agent
                             │
         ┌───────────────────┴───────────────────┐
         │                                       │
         ▼                                       ▼
 Knowledge Base (Hybrid RAG)             Tavily Web Search
         │                                       │
         ▼                                       ▼
FAISS + HuggingFace Embeddings          Latest Web Evidence
         └───────────────────┬───────────────────┘
                             ▼
                     Orchestrator Agent
                             │
                             ▼
                  Parallel Worker Agents
                             │
                             ▼
                      Reducer Agent
                             │
                             ▼
            Image Planning & Generation Agent
                             │
                             ▼
      Final Markdown Blog + AI Generated Images
```

---

# 🧠 Multi-Agent Workflow

## Router Agent

- Determines whether the query should use:
  - Closed Book Mode
  - Open Book Mode
  - Hybrid RAG Mode

---

## RAG Agent

- Loads PDF documents using LangChain Document Loaders.
- Splits documents into semantic chunks using Recursive Character Text Splitter.
- Stores document embeddings in a FAISS Vector Database.
- Retrieves relevant knowledge using HuggingFace Sentence Transformer embeddings.

---

## Research Agent

- Performs real-time web search using Tavily Search API.
- Collects relevant and recent evidence.
- Supplies verified information for factual blog generation.

---

## Orchestrator Agent

- Plans the complete blog structure.
- Breaks the blog into multiple writing tasks.
- Assigns tasks to worker agents.

---

## Worker Agents

- Generate blog sections in parallel.
- Utilize RAG context and live web evidence.
- Produce structured Markdown content.

---

## Reducer Agent

- Merges all generated sections.
- Ensures consistency, coherence, and formatting.
- Produces the final Markdown blog.

---

## Image Planning & Generation Agent

- Determines optimal image placement.
- Generates image prompts using AI.
- Creates relevant AI-generated images.
- Inserts generated images with captions and alt text into the final Markdown blog.

---

# 🛠️ Tech Stack

## AI Frameworks

- LangGraph
- LangChain

---

## Large Language Models

- Google Gemini
- Groq Llama 3.3 70B

---

## Retrieval & Knowledge Base

- Hybrid Retrieval-Augmented Generation (Hybrid RAG)
- LangChain Document Loaders
- Recursive Character Text Splitter
- FAISS Vector Database
- HuggingFace Sentence Transformers
- HuggingFace Embeddings

---

## Web Search

- Tavily Search API

---

## Image Generation

- Google Gemini Image Generation

---

## Frontend

- Streamlit

---

## Programming Language

- Python 3.13

---

# 🚀 Quick Start

## 1. Clone Repository

```bash
git clone https://github.com/priyankakush8890/blog-writing-agents.git
cd blog-writing-agents
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
GROQ_API_KEY=YOUR_GROQ_API_KEY
TAVILY_API_KEY=YOUR_TAVILY_API_KEY
```

---

## 5. Build the FAISS Vector Database

```bash
python rag/build_vector_db.py
```

---

## 6. Launch the Application

```bash
streamlit run bwa_frontend.py
```

---

# 📚 Knowledge Base

The system builds a semantic knowledge base by:

- Loading PDF documents using LangChain Document Loaders
- Splitting documents with Recursive Character Text Splitter
- Generating embeddings using HuggingFace Sentence Transformers
- Storing embeddings in a FAISS Vector Database
- Retrieving relevant context using semantic similarity search

Example knowledge sources include:

- Django
- FastAPI
- LangGraph
- Retrieval-Augmented Generation (RAG)
