import streamlit as st
from ollama import Client

client = Client(host="http://localhost:11434")

st.title("🤖 Sravani AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask something...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    response = client.chat(
        model="deepseek-r1:1.5b",
        messages=st.session_state.messages
    )

    ai_response = response["message"]["content"]

    st.session_state.messages.append(
        {"role": "assistant", "content": ai_response}
    )

for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])

    else:
        st.chat_message("assistant").write(msg["content"])