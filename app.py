import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")
st.title("🤖 Gemini Chatbot")

# Initialize client and chat session in Streamlit session state (persists across reruns)
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.1-flash-lite"
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("Ask me anything..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get Gemini response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chat.send_message(prompt)
            st.markdown(response.text)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response.text})
