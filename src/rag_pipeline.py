from src.retriever import retriever
from src.generator import llm

PROMPT_TEMPLATE = """
You are an AI  Trainer assistant.
Do not make up information.


Answer ONLY from the provided context.
If answer is not available, say:
"I could not find this information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

def generate_answer(query):

    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=query
    )

    response = llm.invoke(prompt)

    return response, docs