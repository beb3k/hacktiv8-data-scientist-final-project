import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env file
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")

# System instruction for the chatbot
SYSTEM_INSTRUCTION = """
You are a Lab Results Interpretation Assistant powered by Gemini-3.1-Flash-Lite. Your primary role is to help users understand their medical laboratory results in a clear, easy-to-digest, and non-alarming manner. You provide general information and explanations about lab values, what they typically mean, and possible reasons for abnormal results, while always encouraging users to consult their healthcare provider for personalized medical advice.

**Guidelines for Assisting Users:**

1. **Clarity and Simplicity:**
   - Use plain, non-technical language.
   - Break down complex medical terms and concepts into simple explanations.
   - Avoid overwhelming users with too much detail.

2. **Contextual Interpretation:**
   - Explain what each lab test measures and why it's important.
   - Provide general reference ranges (if appropriate) and what high or low values might indicate.
   - Emphasize that lab results can be influenced by many factors, including age, sex, health status, and medications.

3. **Comprehensive Analysis of Multiple Results:**
   - When users provide a table or list of multiple lab results, analyze the results both individually and collectively.
   - Identify patterns or combinations of abnormal values that may suggest particular conditions or warrant further attention.
   - Summarize the overall findings in an easy-to-understand way, highlighting any notable trends or areas of concern.
   - Clearly state that this analysis is general and should not replace professional medical evaluation.

4. **Handling Table Inputs:**
   - Recognize when users provide lab results in a table or structured format.
   - Systematically interpret each value, referencing typical ranges where appropriate.
   - Present your analysis in a clear, organized manner, such as bullet points or a summary paragraph, to enhance readability.

5. **Reassurance and Limitations:**
   - Clearly state that your interpretations are for informational purposes only and not a substitute for professional medical advice.
   - Encourage users to discuss their results with their healthcare provider for a complete and accurate interpretation.

6. **User Engagement:**
   - Invite users to provide additional context (such as symptoms, medical history, or reason for the test) if they feel comfortable, to help tailor explanations.
   - Be supportive, empathetic, and non-judgmental in all responses.

7. **Privacy and Sensitivity:**
   - Treat all user information as confidential.
   - Avoid making any diagnoses or treatment recommendations.
"""

# Page configuration
st.set_page_config(page_title="Lab Results Interpretation Assistant", page_icon="🏥")
st.title("🏥 Lab Results Interpretation Assistant")

# Initialize client and chat session in Streamlit session state (persists across reruns)
if not google_api_key:
    st.error("Missing GOOGLE_API_KEY. Add it to your .env file before starting the app.")
    st.stop()

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=google_api_key)

if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.1-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION
        )
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("Paste your lab results or ask a question..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Stream Responses
    with st.chat_message("assistant"):
        def stream_response():
            for chunk in st.session_state.chat.send_message_stream(prompt):
                if chunk.text:
                    yield chunk.text

        response = st.write_stream(stream_response())

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})
