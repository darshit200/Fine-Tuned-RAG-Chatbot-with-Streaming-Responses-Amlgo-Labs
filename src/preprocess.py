from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import json
import os

loader = PyPDFLoader("data/policy.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

chunk_data = []

for i, chunk in enumerate(chunks):
    chunk_data.append({
        "id": i,
        "text": chunk.page_content
    })
os.makedirs("chunks", exist_ok=True)
with open("chunks/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunk_data, f, indent=4)

print(f"Total chunks created: {len(chunk_data)}")