# 🧠 PaperWriterPro

**PaperWriterPro** is an in-development, agentic academic writing system that uses large language models to autonomously plan, write, grade, and refine academic papers.  
It orchestrates multiple specialized agents — from research synthesis to rubric-based evaluation — into a cohesive, intelligent paper-writing workflow.
Meant to help students produce and inspect what academic papers should look like, not to generate work for submission. Use responsibly and refer to your institution’s academic integrity policy.

---

## 🚀 Features

- 🧩 **Agentic Pipeline:** Modular agents for research question generation, synthesis, grading, and section refinement.  
- 📚 **Retrieval-Augmented Generation (RAG):** Grounds content in verified academic sources.  
- 🧾 **Rubric-Aware Grading:** Automatically scores and improves drafts based on academic evaluation criteria.  
- 🧱 **Structured Outputs:** Pydantic-based JSON schemas ensure consistency and deterministic agent communication.  
- ⚙️ **LangGraph Integration:** Supports scalable multi-agent orchestration and state management.  

---

## 🧰 Tech Stack

- **Python 3.11+**
- **uv** (for fast environment management and execution)
- **LangGraph**
- **Pydantic**
- **OpenAI / Gemini / Perplexity APIs** (LLM backends)
- **Chroma / FAISS** (for retrieval components)

---

## 🧑‍💻 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/kdukuray/paperwriterpro.git
cd paperwriterpro
````

### 2. Run with `uv`

Make sure you have [uv](https://github.com/astral-sh/uv) installed.

```bash
uv run main.py
```

*(This will automatically install and run dependencies in a lightweight virtual environment.)*

---

## 🧪 Development Status

🚧 **Currently under active development.**
Core modules (agent orchestration, grading engine, and refinement system) are being built and tested.

---

## 🤝 Contributing

Contributions, ideas, and feedback are welcome!
Please open an issue or submit a pull request to help improve PaperWriterPro.

---

## 📜 License

MIT License © 2025 [Kalelo Dukuray](https://github.com/kdukuray)

