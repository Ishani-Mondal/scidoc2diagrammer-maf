import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
# from configs.config import EMBED_MODEL
MODEL = "gpt-4o"

MAX_ITER = 5
TARGET_SCORE = 4.5

GROBID_URL = "http://127.0.0.1:8070"

EMBED_MODEL = "all-MiniLM-L6-v2"


class Retriever:

    def __init__(self, texts):

        self.model = SentenceTransformer(EMBED_MODEL)

        embeddings = self.model.encode(texts)

        dim = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings))

        self.texts = texts

    def search(self, query, k=5):

        q = self.model.encode([query])

        D, I = self.index.search(np.array(q), k)

        return [self.texts[i] for i in I[0]]