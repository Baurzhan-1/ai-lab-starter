import re
from collections import Counter
from data.docs import DOCUMENTS

def _tokenize(text):
    text = text.lower()
    words = re.findall(r'\b\w+\b', text)
    return set(words)

def _calculate_score(query_words, doc_words):
    if not query_words:
        return 0
    intersection = query_words & doc_words
    return len(intersection) / len(query_words)

def retrieve(query: str, top_k: int = 3):
    query_words = _tokenize(query)
    
    scored_docs = []
    for doc in DOCUMENTS:
        doc_words = _tokenize(doc["text"])
        score = _calculate_score(query_words, doc_words)
        if score > 0:
            scored_docs.append((score, doc["text"]))
    
    scored_docs.sort(key=lambda x: x[0], reverse=True)
    
    results = [doc for _, doc in scored_docs[:top_k]]
    
    if not results:
        results = [DOCUMENTS[0]["text"]]
    
    return results