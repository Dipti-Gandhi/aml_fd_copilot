import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from app import askllm
from app import SYSTEM_PROMPT, KNOWLEDGE_BASE

st.title("AML and Fraud Detection Co-Pilot")

load_dotenv()

# Set OpenAI API key from Streamlit secrets
client = OpenAI()

# Set a default model
if "openai_model" not in st.session_state:
    st.session_state["openai_model"] = "gpt-4o-mini"

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    response = []

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "system", "content": KNOWLEDGE_BASE},
        ] + st.session_state.messages
        #stream = askllm(prompt,SYSTEM_PROMPT, KNOWLEDGE_BASE) 

        def stream_and_capture():
            for chunk in askllm(messages):
                delta = chunk.choices[0].delta.content or ""
                response.append(delta)
                yield delta

        #stream = askllm(messages)
        #response = st.write_stream(
        #    chunk.choices[0].delta.content or ""
        #    for chunk in stream
        #)
        st.write_stream(stream_and_capture())

    st.session_state.messages.append({"role": "assistant", "content": "".join(response)})