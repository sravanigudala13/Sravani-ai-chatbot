import streamlit as st
from ollama import Client

# Page Config (must be first Streamlit command)
st.set_page_config(
    page_title="Sravani AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Ollama Client
client = Client(host="http://localhost:11434")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("⚙ Settings")

    model = st.selectbox(
        "Choose Model",
        ["deepseek-r1:1.5b", "gemma3:270m"]
    )

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Main Page
st.title("🤖 Sravani AI Assistant")
st.caption("Powered by Ollama")

# Display old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat Input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Generate response
    with st.spinner("Thinking..."):

        response = client.chat(
            model=model,
            messages=st.session_state.messages
        )

        ai_response = response["message"]["content"]

    # Save AI response
    st.session_state.messages.append(
        {"role": "assistant", "content": ai_response}
    )

    # Show AI response
    with st.chat_message("assistant"):
        st.write(ai_response)

# Download Chat
chat_text = ""

for msg in st.session_state.messages:
    chat_text += f"{msg['role']}: {msg['content']}\n\n"

st.download_button(
    label="📥 Download Chat",
    data=chat_text,
    file_name="chat_history.txt",
    mime="text/plain"
)