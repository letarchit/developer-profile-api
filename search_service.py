import json
import numpy as np
from embedding_service import generate_embeddings, generate_embedding
from similarity import cosine_similarity
from functools import lru_cache


def load_documents() -> list[dict]:
    with open("documents.json", "r", encoding="utf-8") as f:
        documents = json.load(f)
    return documents


# cached the result of all the documents embedding
@lru_cache(maxsize=1)
def get_search_resources() -> tuple(list[dict], np.ndarray):
    documents = load_documents()
    texts = [doc["text"] for doc in documents]
    embeddings = generate_embeddings(texts)
    return documents, embeddings


def search_documents(
    query: str, documents: list[dict], embeddings: np.ndarray, top_k: int = 3
) -> list[dict]:

    query_embedding = generate_embedding(query)

    results = []
    for i, doc_embedding in enumerate(embeddings):
        score = cosine_similarity(query_embedding, doc_embedding)
        results.append(
            {"id": documents[i]["id"], "text": documents[i]["text"], "score": score}
        )

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results[:top_k]


# if __name__ == "__main__":
#     documents, embeddings = get_search_resources()
#     results = search_documents(
#         "Which programming language is used for AI?", documents, embeddings, top_k=3
#     )
#     get_search_resources()
#     get_search_resources()
#     get_search_resources()

#     print(get_search_resources.cache_info())

#     print(json.dumps(results, indent=4))
