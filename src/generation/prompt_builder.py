class PromptBuilder:
    @staticmethod
    def build(query, documents):
        context= "\n\n".join([doc.page_content for doc in documents])

        prompt= f"""
You are a research assistant.

Answer the question ONLY using the provided context.
If the answer is not in the context, say "Not found in provided documents."

Context:
{context}

Question:
{query}

Answer:
"""
        return prompt