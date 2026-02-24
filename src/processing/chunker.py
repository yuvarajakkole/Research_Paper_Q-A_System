from langchain_text_splitters import RecursiveCharacterTextSplitter

class Chunker:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=200,
            length_function=len,
        )

    def split(self, documents):
        chunks = self.splitter.split_documents(documents)
        print("Chunks after splitting:", len(chunks))
        return chunks