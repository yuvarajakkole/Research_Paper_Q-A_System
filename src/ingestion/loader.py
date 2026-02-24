from langchain_community.document_loaders import PyPDFLoader
import os

class Loader:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def load(self):
        documents = []

        for file in os.listdir(self.folder_path):
            if file.endswith(".pdf"):
                loader = PyPDFLoader(os.path.join(self.folder_path, file))
                documents.extend(loader.load())  #  important

        return documents