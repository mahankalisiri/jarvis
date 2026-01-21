import streamlit as st
import requests

st.set_page_config(page_title="Jarvis", page_icon="🤖")
st.title("Jarvis Enterprise Assistant")

API_URL = "http://127.0.0.1:8000/ask"

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("How can I help you?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call the API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(API_URL, json={"text": prompt})
                if response.status_code == 200:
                    api_response = response.json().get("response", "No response from API.")
                    st.markdown(api_response)
                    st.session_state.messages.append({"role": "assistant", "content": api_response})
                else:
                    error_msg = f"Error {response.status_code}: {response.text}"
                    st.error(error_msg)
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to the API. Is the server running? (cd api && uvicorn main:app --reload)")
            except Exception as e:
                st.error(f"An error occurred: {e}")
