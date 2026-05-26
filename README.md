# 📄 Fine-Tuned RAG Chatbot with Streaming Responses

An AI-powered Retrieval-Augmented Generation (RAG) chatbot built using:

- LangChain
- Ollama
- FAISS
- Streamlit
- Qwen 2.5 LLM
- Nomic Embedding Model

The chatbot answers user questions based on uploaded documents by retrieving relevant text chunks from a vector database and generating grounded responses using a local Large Language Model (LLM).

---

# 🚀 Features

✅ Document preprocessing and chunking  
✅ Semantic embeddings using Ollama embeddings  
✅ FAISS vector database integration  
✅ Retrieval-Augmented Generation (RAG) pipeline  
✅ Local LLM inference using Qwen 2.5  
✅ Real-time streaming responses  
✅ Source chunk display for grounded answers  
✅ Streamlit chatbot UI  
✅ Chat reset functionality  
✅ Fully local execution (No OpenAI API required)

---

# 🏗️ Project Architecture

```text
                ┌────────────────────┐
                │   PDF Document     │
                └─────────┬──────────┘
                          │
                          ▼
              ┌─────────────────────┐
              │  Text Preprocessing │
              │  & Chunking         │
              └─────────┬───────────┘
                        │
                        ▼
            ┌────────────────────────┐
            │  Embedding Generation  │
            │  (nomic-embed-text)    │
            └─────────┬──────────────┘
                      │
                      ▼
              ┌───────────────────┐
              │   FAISS Vector DB │
              └─────────┬─────────┘
                        │
                        ▼
              ┌───────────────────┐
              │ Semantic Retrieval│
              └─────────┬─────────┘
                        │
                        ▼
             ┌─────────────────────┐
             │ Prompt Construction │
             └─────────┬───────────┘
                       │
                       ▼
             ┌─────────────────────┐
             │  Qwen2.5 : 1.5B LLM │
             └─────────┬───────────┘
                       │
                       ▼
             ┌─────────────────────┐
             │ Streaming Response  │
             └─────────────────────┘
```

---

# 📂 Project Structure

```text
rag-chatbot/
│
├── data/
│   └── policy.pdf
│
├── chunks/
│   └── chunks.json
│
├── vectordb/
│   └── faiss_index/
│
├── src/
│   ├── preprocess.py
│   ├── embed_store.py
│   ├── retriever.py
│   ├── generator.py
│   └── rag_pipeline.py
│
├── app.py
├── requirements.txt
└── README.md
```
# Scrrenshots 
<img width="1920" height="1080" alt="Screenshot (38)" src="https://github.com/user-attachments/assets/d443bc33-2d79-45b3-8e18-a84d0273ffb9" />
<img width="1920" height="1080" alt="Screenshot (39)" src="https://github.com/user-attachments/assets/caf482df-9670-4456-9dad-0973bb61f3f3" />


---

# 🧠 Model & Embedding Choices

## LLM Used

### Qwen2.5 : 1.5B

Reason for selection:
- Lightweight and efficient
- Good instruction-following capability
- Runs locally using Ollama
- Suitable for low-resource environments

Model:
```bash
qwen2.5:1.5b
```

---

## Embedding Model Used

### Nomic Embed Text

Reason for selection:
- High-quality semantic embeddings
- Fast embedding generation
- Works efficiently with FAISS
- Optimized for retrieval tasks

Embedding Model:
```bash
nomic-embed-text
```

---

# ⚙️ Installation & Setup

## 1. Clone Repository

```bash
git clone <your-github-repo-url>
cd rag-chatbot
```


## 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate


---

## 3. Install Dependencies

pip install -r requirements.txt


# 📥 Pull Required Models

## Pull Qwen Model

ollama pull qwen2.5:1.5b
```

## Pull Embedding Model

ollama pull nomic-embed-text

---

# 📄 Document Preprocessing

This performs:
- PDF loading
- Text cleaning
- Chunking
- JSON chunk storage


# 🧩 Create Embeddings & Vector Database

This performs:
- Embedding generation
- FAISS indexing
- Local vector database storage

Generated files:

```text
vectordb/faiss_index/index.faiss
vectordb/faiss_index/index.pkl
```

---

# 🔍 RAG Pipeline Workflow

The chatbot follows these steps:

1. User submits query
2. Query converted into embedding
3. FAISS retrieves relevant chunks
4. Retrieved chunks injected into prompt
5. Qwen2.5 generates grounded response
6. Response streamed in real-time
7. Source chunks displayed in UI

---

# 💬 Run Streamlit Chatbot
streamlit run app.py
```

Application opens at:

http://localhost:8501
```

# ✨ Streaming Response Support

The chatbot supports simulated real-time streaming by progressively rendering generated tokens in the Streamlit interface.

# 🧪 Sample Queries

## Query 1

```text
What information is collected in the privacy policy?
```

---

## Query 2

```text
What are the terms for account termination?
```

---

## Query 3

```text
How does the company use user data?
```

---

## Query 4

```text
What are the refund conditions mentioned in the document?
```

---

# 📚 Source Grounding

The chatbot displays retrieved source chunks used to generate answers, helping reduce hallucinations and improve transparency.

---

# ⚠️ Limitations

- Small local LLM may occasionally generate incomplete answers
- Retrieval quality depends on chunking strategy
- Long prompts may increase response time
- Streaming is simulated word-by-word in Streamlit
------

# 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Ollama
- FAISS
- Qwen2.5
- Nomic Embeddings

---

# 👨‍💻 Author

Darshit Sharma

AI Engineer Assignment  

```
