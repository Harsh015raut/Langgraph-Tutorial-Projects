# 🚀 LangGraph Workflows Playground

![LangGraph](https://img.shields.io/badge/LangGraph-Workflows-blueviolet?style=for-the-badge&logo=python)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-orange?style=for-the-badge&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

> **A hands-on collection of LangGraph workflow demos, from sequential and parallel flows to chatbots with persistent memory and interactive UIs.**

---

## 🧩 What is this?

This repository is a **comprehensive playground** for experimenting with [LangGraph](https://github.com/langchain-ai/langgraph) — a powerful framework for building stateful, multi-step, and persistent LLM workflows. Each folder demonstrates a different workflow pattern, from simple prompt chaining to advanced chatbots with UI and database integration.

---

## ✨ Features

- **Sequential, Parallel, Conditional, and Iterative Workflows**
- **Chatbots with Streamlit UI**
- **Persistent Memory & Threaded Conversations**
- **Database-Connected Chatbots**
- **Ready-to-run Jupyter Notebooks & Streamlit Apps**
- **Modular, Extensible, and Well-Documented Code**

---

## 📁 Folder Structure

```plaintext
Langgraph/
│
├── .env
├── requirements.txt
├── 1_Sequential_Workflows/
│   ├── 1_bmi_calculator_workflow.ipynb
│   ├── 2_LLM_Workflow_QA.ipynb
│   └── 3_Prompt_chaining.ipynb
├── 2_Parallel_Workflows/
│   ├── batsman_workflow.ipynb
│   └── upsc_essay_workflow.ipynb
├── 3_Conditional_Workflows/
│   ├── quadratic_equation.ipynb
│   └── Review_Handling.ipynb
├── 4_Iterative_Workflows/
│   └── X_post_generation.ipynb
├── 5_ChatBot/
│   └── chatbot_rag.ipynb
├── 6_Persistence/
│   └── persistence.ipynb
├── 7_ChatbotwithUI/
│   ├── langgraph_backend.py
│   └── streamlit_frontend.py
├── 8_Streaminglangg/
│   ├── langgraph_backend.py
│   └── streamlit_frontend.py
├── 9_ResumeChat/
│   ├── langgraph_backend.py
│   └── streaming_frontend_threading.py
├── 10_ChatwithDB/
│   ├── langgraph_backend.py
│   └── streaming_frontend_threading.py
└── langg/
```

---

## 🖼️ Screenshots

<p align="center">
  <img src="https://user-images.githubusercontent.com/674621/230751303-9c7c9c8e-6b7c-4b8a-9b8e-2b8e2e2e2e2e.png" width="600" alt="LangGraph Workflow Example"/>
  <br>
  <i>Sample LangGraph workflow visualization (replace with your own screenshots!)</i>
</p>

---

## ⚡ Quickstart

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/langgraph-workflows.git
cd langgraph-workflows
```

### 2. Install Requirements

```bash
pip install -r requirements.txt
```

### 3. Set up Environment

Copy `.env.example` to `.env` and fill in your API keys (e.g., OpenAI).

### 4. Run Jupyter Notebooks

```bash
jupyter notebook
```
Open any notebook in the folders to explore and run workflows.

### 5. Run Streamlit Apps

```bash
cd 7_ChatbotwithUI
streamlit run streamlit_frontend.py
```
Or try other Streamlit apps in `8_Streaminglangg`, `9_ResumeChat`, or `10_ChatwithDB`.

---

## 🛠️ Notable Workflows

| Folder | Description |
|--------|-------------|
| **1_Sequential_Workflows** | Step-by-step LLM pipelines (BMI calculator, prompt chaining, QA) |
| **2_Parallel_Workflows**   | Run multiple LLM tasks in parallel (e.g., essay generation) |
| **3_Conditional_Workflows**| Branching logic (e.g., quadratic solver, review handling) |
| **4_Iterative_Workflows**  | Loops and iterative LLM calls (e.g., X post generator) |
| **5_ChatBot**              | Basic chatbot with retrieval-augmented generation |
| **6_Persistence**          | Workflows with persistent memory (InMemorySaver) |
| **7_ChatbotwithUI**        | Streamlit chatbot UI with LangGraph backend |
| **8_Streaminglangg**       | Streaming LLM responses in Streamlit |
| **9_ResumeChat**           | Multi-threaded chat with conversation history |
| **10_ChatwithDB**          | Chatbot with database integration |

---

## 🧑‍💻 Usage Example

```python
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI

llm = ChatOpenAI()
graph = StateGraph(...)
# Add nodes, edges, and compile as shown in the notebooks!
```

---

## 📚 Learn More

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain](https://python.langchain.com/)
- [Streamlit](https://streamlit.io/)

---

## 🙌 Contributing

Pull requests, issues, and suggestions are welcome! Please open an issue or PR.

---

## 📄 License

MIT License

---

<p align="center">
  <img src="https://img.shields.io/badge/Happy-Coding-ff69b4?style=for-the-badge" alt="Happy Coding"/>
</p>