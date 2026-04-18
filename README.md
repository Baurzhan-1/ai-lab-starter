# AI Lab Starter

A simple AI agent system with RAG pipeline and evaluation layer.

## Stack
- Python
- FastAPI
- OpenAI API

## Setup
```bash
cd ai-lab-starter
pip install -r requirements.txt
```

Create `.env` file:
```
OPENAI_API_KEY=your_key_here
```

## Run
```bash
uvicorn app.main:app --reload
```

## API
- POST `/ask?query=your question`
- GET `/health`

## Structure
- `app/agent.py` - Main agent logic
- `app/rag.py` - Retrieval
- `app/llm.py` - LLM calls
- `app/eval.py` - Evaluation
- `app/main.py` - FastAPI app
- `data/docs.py` - Knowledge base