
import streamlit as st

from app.services.generation_service import generate_answer


st.set_page_config(
    page_title="Enterprise AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Document Intelligence")
st.caption("AI-powered PDF + Web Search + Hybrid Assistant")

# Sidebar
st.sidebar.title("AI Settings")

mode_options = {
    "Hybrid AI (PDF + Web)": "hybrid",
    "Document Search (PDF only)": "document",
    "Web Search (Internet only)": "web"
}

selected_mode = st.sidebar.selectbox(
    "Select AI Mode",
    options=list(mode_options.keys()),
    index=0
)

current_mode = mode_options[selected_mode]

st.sidebar.info(
    "Hybrid AI: Combines uploaded PDF documents "
    "and internet search results.\n\n"
    "Document: Searches uploaded PDFs only.\n\n"
    "Web: Searches the internet using Tavily."
)

st.sidebar.divider()

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input("Ask anything...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("AI is searching and generating your answer..."):
            try:
                answer = generate_answer(
                    question,
                    mode=current_mode
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")
