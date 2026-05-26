from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import OllamaLLM

embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

db = FAISS.load_local(
    "vectordb/faiss_index",
    embedding_model,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever(search_kwargs={"k": 3})