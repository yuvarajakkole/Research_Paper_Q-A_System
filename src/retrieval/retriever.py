from langchain_community.vectorstores import FAISS
from src.processing.embedder import EmbeddingModel

class Retriever:
    def __init__(self, store_path):

        self.embedding_model = EmbeddingModel().get_model()

        self.store = FAISS.load_local(
            store_path,
            self.embedding_model,
            allow_dangerous_deserialization=True
        )

        print("Total vectors in index:", self.store.index.ntotal)

    def retrieve(self, query, k=3):
        docs = self.store.similarity_search(query, k=k)
        return docs