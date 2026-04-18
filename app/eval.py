def evaluate(answer: str):
    score = 0

    if len(answer) > 50:
        score += 1
    if "AI" in answer or "system" in answer:
        score += 1

    return {
        "score": score,
        "quality": "good" if score == 2 else "basic"
    }