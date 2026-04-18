from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

class VectorStore:
    def __init__(self):
        self.data = []

    def add(self, text):
        vec = model.encode(text)
        self.data.append(vec)

    def similarity(self, text):
        vec = model.encode(text)
        sims = [np.dot(vec, v)/(np.linalg.norm(vec)*np.linalg.norm(v)) for v in self.data]
        return max(sims) if sims else 0

store = VectorStore()