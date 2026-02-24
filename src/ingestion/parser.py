import re
from langchain_core.documents import Document

class DocumentParser:

    def parse(self, documents):
        # For now, do not merge documents
        return documents

# class DocumentParser:
#     def parse(self, documents):
#         """
#         Cleans text inside Document objects.
#         Returns: List[Document]
#         """
#         cleaned_docs=[]
#         for doc in documents:
#             text= doc.page_content

#             text=re.sub(r"\s+", " ", text) # Replace multiple whitespace characters with a single space

#             cleaned_docs.append(
#                 Document(
#                     page_content=text.strip(), # Remove leading and trailing whitespace
#                     metadata= doc.metadata
#                 )
#             )
#             return cleaned_docs