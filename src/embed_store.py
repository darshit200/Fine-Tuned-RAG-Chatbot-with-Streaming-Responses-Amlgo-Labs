import json
import os

from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings

with open("chunks/chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

texts = [chunk["text"] for chunk in chunks]

print(f"Loaded {len(texts)} chunks")

embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)


vectorstore = FAISS.from_texts(
    texts,
    embedding_model
)

os.makedirs("vectordb/faiss_index", exist_ok=True)

vectorstore.save_local("vectordb/faiss_index")

print("FAISS vector DB created successfully")