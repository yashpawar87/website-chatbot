import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.title("Website RAG Chatbot")
        st.markdown(
            "This chatbot is designed to answer questions based on the "
            "content from the specified WordPress website."
        )
        st.markdown("---") 