import sys
import os

# Add root folder to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from frontend.components.sidebar import render_sidebar
from frontend.components.chat_ui import display_chat_message, render_chat_history
from frontend.api_client import ask_question

st.set_page_config(page_title="Website Chatbot", page_icon="💬", layout="wide")

def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []

def main():
    init_session_state()
    render_sidebar()
    
    st.title("💬 Website Knowledge Assistant")
    
    # Render existing history
    render_chat_history(st.session_state.messages)
    
    # User input
    if prompt := st.chat_input("Ask a question about the website..."):
        # Add user message to state and display
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        # Get bot response
        with st.spinner("Thinking..."):
            response = ask_question(prompt)
            
        answer = response.get("answer", "I could not find an answer.")
        sources = response.get("sources", [])
        
        # Add assistant message to state and display
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })
        display_chat_message("assistant", answer, sources)

if __name__ == "__main__":
    main()
