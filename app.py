import streamlit as st
from pathlib import Path
import subprocess
import sys

# Build ChromaDB index automatically on first run in the cloud
BASE_DIR = Path(__file__).resolve().parent
if not (BASE_DIR / "chroma_db").exists():
    subprocess.run([sys.executable, str(BASE_DIR / "ingest.py")], check=True)

from generate import generate_answer

st.set_page_config(page_title="Policy Support Bot", page_icon="🛍️")
st.title("🛍️ E-Commerce Policy Assistant")

# Keep chat history across user messages
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input box
if prompt := st.chat_input("Ask a question about returns, refunds, or damaged items..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Checking policies..."):
            answer, sources = generate_answer(prompt, k=3)
            st.markdown(answer)
            with st.expander("View retrieved policy sources"):
                for i, src in enumerate(sources, 1):
                    st.markdown(f"**Source {i}:** {src}")

    st.session_state.messages.append({"role": "assistant", "content": answer})