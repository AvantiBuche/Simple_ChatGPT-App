import streamlit as st
import requests

st.title("Hey, I'am Avanti. This is my first ChatGPT Clone")

user_input = st.text_input("Ask me anything :) ")

if st.button("Send"):
    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": user_input}
    )
    if response.ok:
        try:
            st.write(response.json().get("response", ""))
        except ValueError:
            st.error("Received invalid JSON from server")
    else:
        try:
            err = response.json().get("error") or response.json().get("detail")
        except ValueError:
            err = response.text
        st.error(f"Server error: {err}")