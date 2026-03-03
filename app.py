import streamlit as st
import requests

def chat(message):
    """Chat using local Ollama"""
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": "llama2",
        "prompt": message,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload)
        result = response.json()
        return result['response']
    except:
        return "Error connecting to AI"

# Streamlit UI
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

st.title("🤖 AI Chatbot")
st.caption("Powered by Llama 2 (Local)")

# Initialize chat history
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat(prompt)
            st.markdown(response)
    
    # Add to history
    st.session_state.messages.append({"role": "assistant", "content": response})