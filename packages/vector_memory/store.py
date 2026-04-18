# Vector memory storage modulefrom sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

class VectorStore:
    def __init__(self):
        self.data = []

    def add(self, text):
        if not text:
            return
        vec = model.encode(text)
        self.data.append(vec)

    def similarity(self, text):
        if not self.data:
            return 0

        vec = model.encode(text)

        sims = [
            float(np.dot(vec, v) / (np.linalg.norm(vec) * np.linalg.norm(v)))
            for v in self.data
        ]

        return max(sims)

store = VectorStore()