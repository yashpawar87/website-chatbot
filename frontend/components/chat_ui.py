import streamlit as st

def display_chat_message(role: str, content: str, sources: list = None):
    with st.chat_message(role):
        st.markdown(content)
        if sources:
            st.markdown("---")
            st.markdown("**Sources:**")
            for source in sources:
                st.markdown(f"- [{source.get('title', 'Link')}]({source.get('url', '#')})")

def render_chat_history(messages):
    for message in messages:
        display_chat_message(
            role=message["role"],
            content=message["content"],
            sources=message.get("sources", [])
        )
