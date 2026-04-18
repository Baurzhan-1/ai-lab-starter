from app.rag import retrieve
from app.llm import generate_answer
from app.eval import evaluate

def run_agent(query: str):
    context = retrieve(query)
    answer = generate_answer(query, context)
    score = evaluate(answer)

    return {
        "query": query,
        "context": context,
        "answer": answer,
        "evaluation": score
    }