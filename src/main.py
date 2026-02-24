from dotenv import load_dotenv
import os
from src.rag_pipeline import RAGPipeline

load_dotenv()

if __name__ == "__main__":

    rag = RAGPipeline("data/vector_store")

    while True:
        query = input("\nEnter your query: ")
        if query == "end":
            break
        answer = rag.run(query)
        print("\nAnswer:\n", answer)


# if __name__ == "__main__":

#     rag = RAGPipeline()

#     print("Building index...")
#     rag.build_index()

#     print("Index built successfully.")
