# Healthcare Agentic AI 🏥🤖

A **Conversational AI system** for healthcare, built with **FastAPI**, **LangGraph**, and **ChromaDB**.  
This project demonstrates RESTful APIs, GraphQL APIs, and agentic design patterns for conversational agents.  

## 🚀 Features
- REST API with FastAPI (`/ask`, `/health-info`)
- GraphQL schema for healthcare data
- Agentic workflows with LangGraph
- Vector search using ChromaDB
- Modular microservices (Python + Node.js)
- Cloud-ready (Docker + GCP deploy option)

## 📂 Project Structure
    healthcare_agentic_ai/
    │── app/
    │ ├── main.py # FastAPI entrypoint
    │ ├── routes/ # REST & GraphQL routes
    │ └── agents/ # Agent logic (LangGraph)
    │── data/ # Healthcare sample data
    │── tests/ # Unit tests
    │── requirements.txt # Dependencies
    │── README.md # Project doc


## 🛠 Setup

    git clone https://github.com/your-username/healthcare-agentic-ai.git
    cd healthcare-agentic_ai
    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Open in browser: http://127.0.0.1:8000