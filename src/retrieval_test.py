from src.processing.embedder import EmbeddingModel
from src.vectorstore.faiss_store import FAISSVectorestore

def test_retrieval():
    embadding= EmbeddingModel()
    embedding_model= embadding.get_model()

    vectore_store= FAISSVectorestore("data/vectore_store")
    vectoredb = vectore_store.load(embedding_model)

    query= input("\n Enter your query: ")
    result= vectoredb.similarity_search(query, k=3)
    print("\n Top 3 similar chunks:")
    for i, doc in enumerate(result):
        print(f"Chunk {i+1}: {doc.page_content[:200]}...")
        print("\n")
    
if __name__=="__main__":
    test_retrieval()