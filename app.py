import html
import subprocess
import sys
from pathlib import Path

import streamlit as st

# Build ChromaDB index automatically on first run in the cloud
BASE_DIR = Path(__file__).resolve().parent
if not (BASE_DIR / "chroma_db").exists():
    subprocess.run([sys.executable, str(BASE_DIR / "ingest.py")], check=True)

from generate import generate_answer

st.set_page_config(
    page_title="Policy Support Bot",
    page_icon="🛍️",
    layout="centered",
)

# Warm & Friendly Custom CSS (safe for both Light and Dark Mode)
st.markdown(
    """
    <style>
        /* Soft cream app background & readable dark text */
        .stApp {
            background-color: #FAF8F5;
            color: #2D2926;
        }

        /* Ensure headers, paragraphs, and markdown stay dark */
        .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp li, .stApp span, .stApp label {
            color: #2D2926 !important;
        }

        /* Clean sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #F3EFE9;
            border-right: 1px solid #E5DDD3;
        }
        [data-testid="stSidebar"] * {
            color: #2D2926 !important;
        }

        /* Rounded chat message cards with explicit dark text */
        [data-testid="stChatMessage"] {
            background-color: #FFFFFF;
            border: 1px solid #ECE5DC;
            border-radius: 16px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            box-shadow: 0 2px 6px rgba(45, 41, 38, 0.04);
            color: #2D2926 !important;
        }
        [data-testid="stChatMessage"] p,
        [data-testid="stChatMessage"] li,
        [data-testid="stChatMessage"] span,
        [data-testid="stChatMessage"] strong {
            color: #2D2926 !important;
        }

        /* Chat input box contrast fix */
        [data-testid="stChatInput"] textarea {
            background-color: #FFFFFF !important;
            color: #2D2926 !important;
            caret-color: #2D2926 !important;
        }
        [data-testid="stChatInput"] textarea::placeholder {
            color: #8C8279 !important;
        }

        /* Keep expander headers readable */
        [data-testid="stExpander"] summary,
        [data-testid="stExpander"] summary * {
            color: #2D2926 !important;
        }

        /* Terracotta accent buttons with crisp white text */
        .stButton > button {
            background-color: #D96B4F !important;
            color: #FFFFFF !important;
            border: none;
            border-radius: 10px;
            padding: 0.45rem 1rem;
            font-weight: 500;
            transition: background-color 0.2s ease;
        }
        .stButton > button * {
            color: #FFFFFF !important;
        }
        .stButton > button:hover {
            background-color: #C25A3F !important;
        }

        /* Source excerpt card */
        .source-card {
            background-color: #FAF8F5;
            border-left: 3px solid #D96B4F;
            border-radius: 8px;
            padding: 0.75rem 1rem;
            margin-bottom: 0.5rem;
            font-size: 0.9rem;
            color: #4A443F !important;
            line-height: 1.5;
        }
        .source-title {
            font-weight: 600;
            color: #D96B4F !important;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 0.25rem;
        }

        /* Hide default Streamlit footer */
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)


def render_sources(sources):
    """Render retrieved policy chunks as styled cards."""
    with st.expander("View retrieved policy sources"):
        for i, src in enumerate(sources, 1):
            safe_text = html.escape(str(src)).replace("\n", "<br>")
            st.markdown(
                f'<div class="source-card">'
                f'<div class="source-title">Policy Excerpt {i}</div>'
                f"{safe_text}</div>",
                unsafe_allow_html=True,
            )


# Sidebar
with st.sidebar:
    st.markdown("### 🛍️ Policy Assistant")
    st.caption(
        "Ask about returns, refunds, exchanges, shipping, or damaged items. "
        "Every answer is grounded directly in our store policies."
    )
    st.divider()
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Header
st.markdown(
    """
    <h1 style="margin-bottom: 0.2rem; color: #2D2926;">🛍️ E-Commerce Policy Assistant</h1>
    <p style="color: #6B625B; margin-bottom: 1.5rem;">
        Have a question about our policies? Ask below and I'll find the exact answer for you.
    </p>
    """,
    unsafe_allow_html=True,
)

# Keep chat history across user messages
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    avatar = "🧑" if msg["role"] == "user" else "🛍️"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        if msg.get("sources"):
            render_sources(msg["sources"])

# Chat input box
if prompt := st.chat_input("Ask a question about returns, refunds, or damaged items..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🛍️"):
        with st.spinner("Checking policies..."):
            answer, sources = generate_answer(prompt, k=3)
            st.markdown(answer)
            render_sources(sources)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )