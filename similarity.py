import numpy as np


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    # validate vector dimension
    if a.ndim != 1 or b.ndim != 1 or a.shape != b.shape:
        raise ValueError("Invalid document vactor")
    # calculate dot product
    dot_product = np.dot(a, b)
    # calculate magnitude of a
    mag_a = np.linalg.norm(a)
    # calculate magnitude of b
    mag_b = np.linalg.norm(b)
    # handle zero vector
    if mag_a == 0 or mag_b == 0:
        raise ValueError("Cosine similarity is not defined by zero vectors")
    # return cosine similarity
    return float(dot_product / (mag_a * mag_b))


if __name__ == "__main__":
    a = np.array([1, 0])
    b = np.array([1, 0])

    print(cosine_similarity(a, b))
