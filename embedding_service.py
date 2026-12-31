import numpy as np
from sentence_transformers import SentenceTransformer
from functools import lru_cache


@lru_cache(maxsize=1)
def get_model():
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def generate_embedding(text: str) -> np.ndarray:
    return get_model().encode(text, normalize_embeddings=True)


def generate_embeddings(texts: list[str]) -> np.ndarray:
    return get_model().encode(texts, normalize_embeddings=True)
