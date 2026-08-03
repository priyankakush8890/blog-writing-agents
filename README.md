# 🚀 Multi-Agent AI Blog Writing System with Hybrid RAG

A production-grade **Multi-Agent AI Blog Writing System** built using **LangGraph**, **LangChain**, and **Hybrid Retrieval-Augmented Generation (RAG)**. The system intelligently combines a local knowledge base with live web search to generate accurate, well-structured, and context-aware technical blogs. It also automatically generates relevant AI images and embeds them into the generated blog.

---

# 🌟 Features

- 🤖 Multi-Agent workflow using LangGraph
- 📚 Hybrid RAG (Knowledge Base + Live Web Search)
- 📄 PDF Knowledge Base with FAISS Vector Database
- 🔍 HuggingFace Sentence Transformer Embeddings
- 🌐 Tavily-powered Real-Time Web Research
- 📝 AI Blog Planning and Parallel Content Generation
- 🖼️ Automatic AI Image Generation with Context-Aware Placement
- 🖼️ Automatic Image Captions and Alt Text
- 📑 Markdown Blog Generation
- 📌 Open Book, Closed Book and Hybrid Generation Modes
- 🖥️ Interactive Streamlit Interface
- 📊 Real-time Agent Execution Logs

---

# 🔥 Project Highlights

- Developed a **production-style Multi-Agent AI system** using LangGraph.
- Implemented **Hybrid Retrieval-Augmented Generation (Hybrid RAG)** by combining local PDF knowledge retrieval with live web search.
- Built a **parallel content generation pipeline** using multiple worker agents.
- Implemented **FAISS Vector Search** with HuggingFace Sentence Transformer embeddings.
- Automatically generates **AI images** based on blog content and inserts them into the final blog.
- Supports **Closed Book**, **Open Book**, and **Hybrid** blog generation.
- Produces well-structured Markdown blogs ready for publishing.

---

# 🏗️ System Architecture

The project follows the **Orchestrator–Worker Design Pattern**.

```
                        User Topic
                             │
                             ▼
                        Router Agent
                             │
         ┌───────────────────┴───────────────────┐
         │                                       │
         ▼                                       ▼
   Knowledge Base (FAISS)              Tavily Web Search
         │                                       │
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

- Retrieves relevant information from the local knowledge base.
- Uses FAISS similarity search.
- Generates contextual information using HuggingFace embeddings.

---

## Research Agent

- Searches the web using Tavily Search.
- Collects recent and relevant information.
- Provides evidence for factual blog generation.

---

## Orchestrator Agent

- Creates the overall blog plan.
- Splits the blog into multiple independent writing tasks.

---

## Worker Agents

- Generate blog sections in parallel.
- Use retrieved knowledge and web evidence.
- Produce structured Markdown content.

---

## Reducer Agent

- Combines all generated sections.
- Produces a coherent, high-quality final blog.

---

## Image Planning & Generation Agent

- Determines where images should appear.
- Generates image prompts.
- Creates AI-generated images.
- Inserts generated images into the final Markdown blog with captions and alt text.

---

# 🛠️ Tech Stack

## Frameworks

- LangGraph
- LangChain

---

## Large Language Models

- Google Gemini
- Groq Llama 3.3 70B

---

## Retrieval

- Hybrid RAG
- FAISS Vector Store
- HuggingFace Embeddings
- Sentence Transformers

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

## Language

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

The system indexes PDF documents using:

- Recursive Character Text Splitter
- HuggingFace Sentence Transformers
- FAISS Vector Store

Example knowledge sources include:

- Django
- FastAPI
- LangGraph
- Retrieval-Augmented Generation (RAG)

---


