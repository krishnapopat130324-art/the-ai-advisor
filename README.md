# 🤖 The AI Advisor

### Your Personal AI Tool Consultant — Powered by Advanced Intelligence

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.36+-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)](https://www.langchain.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

# 🌟 Overview

**The AI Advisor** is an intelligent multi-agent system that helps users discover the best AI tools for their specific tasks.

Finding the right AI tool has become increasingly difficult with thousands of new tools launched every year. The AI Advisor simplifies this process by understanding user requirements, searching a curated database of AI tools, evaluating them across multiple dimensions, and providing explainable recommendations in seconds.

---

# ✨ Features

| Feature | Description |
|---------|-------------|
| 🧠 Multi-Agent Architecture | Four AI agents working together |
| 💬 Natural Language Understanding | Understands user queries in plain English |
| 📚 RAG Implementation | Uses ChromaDB for semantic retrieval |
| 📊 Intelligent Scoring | Scores every tool on multiple dimensions |
| 🎯 Explainable AI | Explains why each recommendation was selected |
| 🎨 Premium UI | Modern Streamlit interface with Glassmorphism |
| 🔗 AI Tool Database | Expandable database of real AI tools |
| ⚡ Real-Time Recommendations | Fast analysis and instant results |

---

# 🏗️ System Architecture

```
User Query
      │
      ▼
┌────────────────────────────────────┐
│ User Understanding Agent           │
│ • Understands user intent          │
│ • Extracts requirements            │
└────────────────────────────────────┘
               │
               ▼
┌────────────────────────────────────┐
│ Tool Retrieval Agent               │
│ • Searches ChromaDB                │
│ • Finds similar AI tools           │
└────────────────────────────────────┘
               │
               ▼
┌────────────────────────────────────┐
│ Scoring Agent                      │
│ • Scores every candidate           │
│ • Evaluates five dimensions        │
└────────────────────────────────────┘
               │
               ▼
┌────────────────────────────────────┐
│ Synthesis Agent                    │
│ • Creates final recommendation     │
│ • Generates explanation            │
└────────────────────────────────────┘
               │
               ▼

🎯 Final Recommendation
```

---

# 🛠️ Tech Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python 3.8+ |
| Framework | LangChain / LangGraph |
| Large Language Model | Ollama + Llama 3 |
| Vector Database | ChromaDB |
| Embeddings | Sentence Transformers |
| User Interface | Streamlit |
| Data Processing | Pandas, NumPy |

---

# 🚀 Quick Start

## Prerequisites

- Python 3.8+
- Git
- Ollama

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/krishnapopat130324-art/the-ai-advisor.git

cd the-ai-advisor
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download Llama Model

```bash
ollama pull llama3.2
```

### Initialize Database

```bash
python -c "from utils.database_builder import database_builder; database_builder.build_sample_database()"
```

### Run the Application

```bash
streamlit run ui/dashboard.py
```

Open your browser and visit

```
http://localhost:8501
```

---

# 📊 How It Works

| Step | Description |
|------|-------------|
| 1️⃣ | Describe your task |
| 2️⃣ | AI understands your needs |
| 3️⃣ | Searches the AI tools database |
| 4️⃣ | Scores every matching tool |
| 5️⃣ | Returns the best recommendation |

---

# 💬 Example Queries

```text
"I need to create AI-generated videos for YouTube."

"Help me write blog posts."

"Suggest an AI image generator."

"I want to build a website without coding."

"Recommend an AI research assistant."
```

---

# 🎯 Scoring Dimensions

Each tool is scored from **1–10** across five important dimensions.

| Dimension | Description |
|-----------|-------------|
| 🎯 Accuracy | Solves the requested task effectively |
| 📱 Usability | Easy to learn and use |
| ⚡ Reliability | Produces consistent results |
| 🤖 Agentic Quality | Supports intelligent workflows |
| 💰 Cost Efficiency | Best value for money |

---

# 📁 Project Structure

```text
The-AI-Advisor/
│
├── agents/
│   ├── understanding_agent.py
│   ├── retrieval_agent.py
│   ├── scoring_agent.py
│   └── synthesis_agent.py
│
├── utils/
│   ├── embeddings.py
│   ├── database_builder.py
│   └── evaluator.py
│
├── ui/
│   └── dashboard.py
│
├── config/
│   ├── settings.py
│   └── prompts.yaml
│
├── data/
│
├── vector_db/
│
├── main.py
│
├── requirements.txt
│
└── README.md
```

---

# 📧 Author

**Krishna Popat**


---

<div align="center">

### ⭐ If you found this project helpful, please give it a star!

Made with ❤️ by **Krishna Popat**

🧠 Powered by Advanced AI • Real AI Tools • Instant Recommendations

</div>
