from fastapi import FastAPI
from app.agent import run_agent

app = FastAPI()

@app.post("/ask")
def ask(query: str):
    result = run_agent(query)
    return result

@app.get("/health")
def health():
    return {"status": "ok"}