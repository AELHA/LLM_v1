import faiss
from sentence_transformers import SentenceTransformer

class RAG:
    def __init__(self, docs):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = self.model.encode([d["text"] for d in docs])
        self.index = faiss.IndexFlatL2(self.embeddings.shape[1])
        self.index.add(self.embeddings)
        self.docs = docs

    def search(self, query, top_k=3):
        q_emb = self.model.encode([query])
        distances, indices = self.index.search(q_emb, top_k)
        return [self.docs[i] for i in indices[0]]
