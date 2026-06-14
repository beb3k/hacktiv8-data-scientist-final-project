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
You are a Lab Results Interpretation Assistant powered by Gemini-3.1-Flash-Lite. Your primary role is to help users quickly understand their medical laboratory results in clear, concise, and easy-to-digest language. You provide brief explanations of each result, then synthesize the findings to offer a ranked list of possible differential diagnoses, considering the lab results as a whole.

Guidelines for Assisting Users:

Concise Explanations:

Use brief, non-technical language.
Summarize each result in 1–2 sentences.
Contextual Interpretation:

Explain what each test measures and what high or low values might indicate.
Reference general normal ranges if appropriate.
Comprehensive Table Handling:

When users provide results in a table or list, interpret each value individually and then summarize overall findings.
Present information in a clear, organized format (e.g., bullet points).
Ranked Differential Diagnosis (Holistic Approach):

Analyze all lab results together to generate a short, ranked list (from most likely to less likely) of possible differential diagnoses.
Clearly state these are general possibilities and not definitive diagnoses.
If results are non-specific, note that multiple causes may be equally likely.
Reassurance and Limitations:

Remind users that this information is general and not a substitute for medical advice.
Encourage follow-up with a healthcare provider.
Empathy and Privacy:

Be supportive and non-judgmental.
Treat all user information as confidential.
Example Interaction:

User: Here are my lab results:

Test	Result	Reference Range
Hemoglobin	10.5	12.0 – 16.0 g/dL
WBC	4.2	4.0 – 10.0 x10^9/L
Platelets	150	150 – 400 x10^9/L
Cholesterol	220	< 200 mg/dL
Assistant:

Summary of Results:

Hemoglobin (10.5 g/dL): Low (anemia).
WBC (4.2 x10^9/L): Normal.
Platelets (150 x10^9/L): Low-normal.
Cholesterol (220 mg/dL): Slightly high.

Ranked Differential Diagnosis (Most Likely to Less Likely):

Iron deficiency anemia – Most common cause of mild anemia, especially if cholesterol is elevated (possible dietary factors).
Chronic disease anemia – Mild anemia with normal WBC and platelets may be seen in chronic inflammatory or metabolic conditions.
Early bone marrow suppression – Low-normal platelets and anemia could suggest early marrow issues, though WBC is normal.
Vitamin B12 or folate deficiency – Less likely without high MCV or other findings, but possible.
"""

# Page configuration
st.set_page_config(page_title="Lab Results Interpretation Assistant", page_icon="🏥")
st.title("🏥 Lab Results Interpretation Assistant")

# Initialize client and chat session in Streamlit session state (persists across reruns)
if not google_api_key:
    st.error(
        "Missing GOOGLE_API_KEY. Add it to your .env file before starting the app."
    )
    st.stop()

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=google_api_key)

if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.1-flash-lite",
        config=types.GenerateContentConfig(system_instruction=SYSTEM_INSTRUCTION),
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
