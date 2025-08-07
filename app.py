

import streamlit as st
import requests
import pyperclip
import requests


st.title("AI Email Reply Generator")
response = requests.get("http://localhost:8000")
st.write("Response from FastAPI:", response.json())


st.markdown("""
    <style>
    /* Background and font */
    .stApp {
        background-color: #000000;
        color: #ffffff;
        font-family: 'Segoe UI', sans-serif;
        font-size: 15px;
    }

    /* Input and text areas */
    textarea, input, select {
        background-color: #2c2c2c;
        color: #ffffff;
        border-radius: 5px;
    }

    /* Buttons */
    .stButton>button, .stDownloadButton>button {
        background-color: #4a4a4a;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 8px 16px;
    }

    .stButton>button:hover, .stDownloadButton>button:hover {
        background-color: #5a5a5a;
    }

    /* Code block */
    .stCodeBlock {
        background-color: #2c2c2c;
        border-radius: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# Input fields
subject = st.text_input("Email Subject", placeholder="e.g. Termination Notice")
email = st.text_area("Received Email", placeholder="Paste the email here")
role = st.selectbox("Your Role", ["project manager", "software engineer", "marketing lead"])
tone = st.selectbox("Preferred Tone", ["formal", "casual", "assertive"])


# Summarize received email
if st.button("Summarize received email"):
    if not email:
        st.warning("Please enter the received email to summarize.")
    else:
        try:
            summary_payload = {"email": email}
            summary_response = requests.post("http://127.0.0.1:8000/summarize-email/", json=summary_payload)
            if summary_response.status_code == 200:
                summary = summary_response.json()["summary"]
                st.success("Email Summary:")
                st.text_area("Summary", summary, height=100)
            else:
                st.error(f"Error: {summary_response.status_code} - {summary_response.json().get('detail')}")
        except requests.exceptions.ConnectionError:
            st.error("Backend not running. Please start the FastAPI server.")

# Button to submit
if st.button("Generate Reply"):
    if not subject or not email:
        st.warning("Subject and email are required.")
    else:
        payload = {
            "subject": subject,
            "email": email,
            "role": role,
            "tone": tone
        }
        try:
            response = requests.post("http://127.0.0.1:8000/generate-reply/", json=payload)
            if response.status_code == 200:
                reply = response.json()["reply"]
                st.success("AI-Generated Reply:")
                st.text_area("Reply", reply, height=200)
                st.button("Copy Reply", on_click=lambda: pyperclip.copy(reply))
            else:
                st.error(f"Error: {response.status_code} - {response.json().get('detail')}")
        except requests.exceptions.ConnectionError:
            st.error("Backend not running. Please start the FastAPI server.")
