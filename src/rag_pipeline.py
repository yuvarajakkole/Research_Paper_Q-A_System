from src.retrieval.retriever import Retriever
from src.generation.prompt_builder import PromptBuilder
from src.generation.llm import LLM
from src.processing.embedder import EmbeddingModel

class RAGPipeline:
    def __init__(self, store_path):
        self.retriever= Retriever(store_path)
        self.embedder= EmbeddingModel()
        self.llm=LLM()

    def run(self,query):
        doc = self.retriever.retrieve(query)
        prompt= PromptBuilder.build(query, doc)
        answer= self.llm.generate(prompt)
        return answer





# from src.ingestion.loader import Loader
# from src.ingestion.parser import DocumentParser
# from src.processing.chunker import Chunker
# from src.processing.embedder import EmbeddingModel
# from src.vectorstore.faiss_store import FAISSStore

# class RAGPipeline:

#     def build_index(self):

#         loader = Loader("data/researchPapers")
#         raw_docs = loader.load()

#         print("\nInspecting first 5 documents:")
#         for i, doc in enumerate(raw_docs[:5]):
#             print(f"\nDoc {i+1} length:", len(doc.page_content))

#         parser = DocumentParser()
#         parsed_docs = parser.parse(raw_docs)

#         chunker = Chunker()
#         chunks = chunker.split(parsed_docs)

#         print("Total chunks created:", len(chunks))

#         embedding_model = EmbeddingModel().get_model()

#         FAISSStore.create_and_save(
#             chunks,
#             embedding_model,
#             "data/vector_store"
#         )
#         print("Raw docs count:", len(raw_docs))










# ## this is rag pipeline which will run the entire process of loading, parsing, chunking, embedding and creating vectore store index for the research papers---


# from src.ingestion.loader import DocumentLoader
# from src.ingestion.parser import DocumentParser
# from src.processing.chunker import DocumentChunker
# from src.processing.embedder import EmbeddingModel
# from src.vectorstore.faiss_store import FAISSVectorestore

# class RAGPipeline:
#     def __init__(self):
#         self.data_path= "data/researchPapers"
#         self.vectore_store_path= "data/vectore_store"

#         self.loader= DocumentLoader(self.data_path)
#         self.parser= DocumentParser()
#         self.chunker= DocumentChunker()
#         self.embedder= EmbeddingModel()
#         self.vectore_store_path= FAISSVectorestore(self.vectore_store_path)

#     def run(self):
#         print("Starting RAG Pipeline...")
#         print("Loading documents...")
#         documents= self.loader.load()

#         print("Parsing documents...")
#         cleaned_docs= self.parser.clean(documents)

#         print("Chunking documents...")
#         chunks= self.chunker.split(cleaned_docs)

#         print("loading embedding model...")
#         embedding_model = self.embedder.get_model()

#         print("Creating vectore store FAISS index...")
#         vectordb = self.vectore_store_path. create(chunks, embedding_model)

#         print("Saving vectore store index...")
#         self.vectore_store_path.save(vectordb)

#         print("RAG ingestion pipeline completed successfully!")