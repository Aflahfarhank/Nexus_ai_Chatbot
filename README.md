# Nexus AI

### Intelligent Conversations. Persistent Memory.

**Nexus AI** is a full-stack conversational AI application designed to deliver intelligent, contextual, and personalized conversations using Large Language Models.

Unlike traditional chatbots, Nexus AI aims to go beyond individual prompts by maintaining conversation context and building persistent memory to make interactions more meaningful over time.

> Not just an AI that responds. An AI that remembers.

## ✨ Features

- **AI-Powered Conversations** — Generate intelligent responses using OpenAI models.
- **Contextual Understanding** — Maintain context throughout conversations.
- **Short-Term Memory** — Remember previous messages within a conversation.
- **Long-Term Memory** — Store and retrieve useful information across sessions.
- **Modern Chat Interface** — Responsive and intuitive conversational UI.
- **Scalable Architecture** — Modular backend designed for future AI capabilities.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, Vite |
| AI Model | OpenAI API |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Environment | uv |
| Testing | Pytest |
| Deployment | Docker (planned) |

## 🏗️ Architecture

```text
       USER
         |
         v
   REACT FRONTEND
         |
         v
    FASTAPI BACKEND
         |
         v
   CHAT ORCHESTRATOR
      /       \
     v         v
  MEMORY     OPENAI
  SERVICE      API
     \         /
      v       v
      RESPONSE
         |
         v
      DATABASE
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12+
- uv
- Node.js and npm
- OpenAI API key

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd nexus-ai
```

### 2. Set up the backend

```bash
uv sync
```

Configure your `.env` file:

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4.1-mini
```

Run the backend:

```bash
uv run uvicorn app.main:app --reload
```

Backend API: `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

### 3. Set up the frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

## 🔮 Future Vision

Nexus AI aims to evolve into a personalized AI assistant with:

- Semantic memory and intelligent retrieval.
- Retrieval-Augmented Generation (RAG).
- Agentic workflows using LangGraph.
- Tool calling and external integrations.
- Multimodal and voice interactions.
- Production-grade monitoring and evaluation.

## 🎯 Project Objective

Nexus AI is an exploration of modern AI engineering, combining LLM integration, backend architecture, frontend development, memory systems, and production-oriented software practices.

---

**Nexus AI** — Building more contextual, personalized, and intelligent AI experiences.
