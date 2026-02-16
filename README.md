# 🚀 Multi-Agent Blog Strategist: An Orchestrator-Worker System

This project is a production-grade AI Agent system built with **LangGraph**. It goes beyond simple prompting by implementing a **Planning-based Architecture** that mimics a real-world content marketing team. The agent doesn't just write; it researches, plans, executes parallel tasks, and self-corrects.

---

## 🏗️ The Architecture: Orchestrator-Worker
This system utilizes the **Orchestrator–Worker design pattern**, consisting of:

* **The Planner (Orchestrator):** Analyzes the user prompt and breaks it down into structured sub-tasks.
* **The Router:** Dynamically decides when to trigger internet research vs. creative writing.
* **Worker Agents:** Specialized nodes that handle **Tavily-powered research**, content drafting, and **Gemini 3** image generation.
* **The Reducer:** Collects parallel outputs and synthesizes them into a cohesive, high-quality blog post with automatic citations.

---

## 🌟 Key Features
* **Planning-based Execution:** Uses a state-based graph to plan the blog structure before writing a single word.
* **AI-Native Research:** Integrated with **Tavily Search** for real-time, factual accuracy and automatic citations.
* **Parallel Processing:** Speeds up generation by running research and image prompting in parallel sub-tasks.
* **Multimodal Integration:** Automatically generates context-aware images using **Google Gemini** to accompany the text.
* **Streamlit UI:** A clean, interview-ready interface for monitoring the agent's "thought process" in real-time.

---

## 🛠️ Tech Stack
* **Framework:** [LangGraph](https://www.langchain.com/langgraph) (State Management & Orchestration)
* **Orchestration:** [LangChain](https://www.langchain.com/)
* **Models:** OpenAI GPT-4o / Gemini 3 Pro (for reasoning), gemini-3-flash-preview(for image generation)
* **Tools:** Tavily AI (Web Research)
* **Frontend:** Streamlit
* **Language:** Python 3.11+

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone [https://github.com/priyankakush8890/blog-writing-agents.git](https://github.com/priyankakush8890/blog-writing-agents.git)
cd blog-writing-agents
