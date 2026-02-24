from langchain_community.vectorstores import FAISS

class FAISSStore:

    @staticmethod
    def create_and_save(chunks, embedding_model, save_path):
        vectorstore = FAISS.from_documents(
            chunks,
            embedding_model
        )
        vectorstore.save_local(save_path)