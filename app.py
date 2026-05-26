import streamlit as st
from src.rag_pipeline import generate_answer
import time

import streamlit as st
import time

from src.rag_pipeline import generate_answer

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="📄",
    layout="wide"
)


st.sidebar.title("⚙️ Configuration")

st.sidebar.markdown("### Current Model")
st.sidebar.success("qwen2.5:1.5b")

st.sidebar.markdown("### Embedding Model")
st.sidebar.info("nomic-embed-text")

st.sidebar.markdown("### Vector Database")
st.sidebar.warning("FAISS")

#chunk
try:
    import json

    with open("chunks/chunks.json", "r", encoding="utf-8") as f:
        chunks = json.load(f)

    chunk_count = len(chunks)

except:
    chunk_count = 0

st.sidebar.markdown("### Indexed Chunks")
st.sidebar.success(f"{chunk_count} chunks")

#clear bttn
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()


st.title("📄 RAG Chatbot")

st.markdown("""
Ask questions from your uploaded documents using:
- Retrieval-Augmented Generation (RAG)
- FAISS Vector Search
- Qwen 2.5 LLM
""")


if "messages" not in st.session_state:
    st.session_state.messages = []

# previous msgs
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


query = st.chat_input("Ask a question about the document...")

if query:

    
    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):

        with st.spinner("Generating response..."):

            answer, docs = generate_answer(query)

        
        response_placeholder = st.empty()

        full_response = ""

        for word in answer.split():

            full_response += word + " "

            response_placeholder.markdown(full_response)

            time.sleep(0.03)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": full_response
            }
        )

        st.markdown("---")
        st.markdown("### 📚 Source Chunks")

        for i, doc in enumerate(docs):

            with st.expander(f"Source Chunk {i+1}"):

                st.write(doc.page_content)

st.markdown("---")

st.markdown(
    """
    <center>
    Built using LangChain + Ollama + FAISS + Streamlit
    </center>
    """,
    unsafe_allow_html=True
)