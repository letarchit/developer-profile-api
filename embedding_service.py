from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentense = "Python is a programming language"

embedding = model.encode(sentense)

print("Embedding :", embedding)
print("Type :", type(embedding))
print("Shape :", embedding.shape)
print("Dimensions", len(embedding))
print("Data type", embedding.dtype)
