import os

USE_MOCK = os.getenv("USE_MOCK", "true").lower() == "true"
USE_OLLAMA = os.getenv("USE_OLLAMA", "false").lower() == "true"
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi")

def generate_answer(query: str, context: list):
    if USE_MOCK:
        return f"Mock answer about {query} based on retrieved context."

    if USE_OLLAMA:
        try:
            import httpx
            response = httpx.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": OLLAMA_MODEL,
                    "prompt": f"Answer the question based on context.\n\nContext: {context}\n\nQuestion: {query}",
                    "stream": False
                },
                timeout=60
            )
            if response.status_code == 200:
                return response.json().get("response", "")
        except Exception:
            pass

    from openai import OpenAI
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENAI_API_KEY")
    )

    prompt = f"""Answer the question based on context.

Context:
{context}

Question:
{query}"""

    response = client.chat.completions.create(
        model="qwen/qwen3-next-80b-a3b-instruct:free",
        messages=[
            {"role": "user", "content": prompt}
        ],
        timeout=120
    )

    return response.choices[0].message.content