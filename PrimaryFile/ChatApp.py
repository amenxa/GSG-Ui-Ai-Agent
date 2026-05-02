import streamlit as st
import time
import random
import uuid
from PIL import Image
import os
from datetime import datetime

st.set_page_config(page_title="GSG Intelligent Chat", page_icon="🧠", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: white; }
    [data-testid="stSidebar"] { background-color: white; border-right: 1px solid #f0f0f0; }
    h1, h2, h3, p, span, label { color: black !important; }
    .stButton>button { border: 1px solid black !important; border-radius: 5px; }
    </style>
    """, unsafe_allow_html=True)

if "all_chats" not in st.session_state:
    st.session_state.all_chats = {}
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = str(uuid.uuid4())
    st.session_state.all_chats[st.session_state.current_chat_id] = []

with st.sidebar:
    st.title("History")
    if st.button("+ New Chat", use_container_width=True):
        new_id = str(uuid.uuid4())
        st.session_state.all_chats[new_id] = []
        st.session_state.current_chat_id = new_id
        st.rerun()

    st.divider()
    for chat_id in reversed(list(st.session_state.all_chats.keys())):
        history = st.session_state.all_chats[chat_id]
        label = history[0]["content"][:20] + "..." if history else "New Chat"
        if st.button(label, key=chat_id, use_container_width=True):
            st.session_state.current_chat_id = chat_id
            st.rerun()

col1, col2 = st.columns([1, 8])

with col1:
    try:
        current_file_path = os.path.abspath(__file__)
        primary_file_dir = os.path.dirname(current_file_path)
        project_root = os.path.dirname(primary_file_dir)
        image_path = os.path.join(project_root, "Images", "logoGSG.png")

        if os.path.exists(image_path):
            st.image(Image.open(image_path), width=70)
        else:
            fallback_path = os.path.join("Images", "logoGSG.png")
            if os.path.exists(fallback_path):
                st.image(Image.open(fallback_path), width=70)
    except Exception:
        pass

with col2:
    st.subheader("GSG Smart AI Agent")

st.divider()


def get_smart_response(user_input):
    user_input = user_input.lower()
    if "your name" in user_input or "who are you" in user_input:
        return "I am the GSG Smart Agent, a custom AI assistant built by Ameen for the AI Bootcamp."
    elif "time" in user_input:
        current_time = datetime.now().strftime("%H:%M:%S")
        return f"The current system time is {current_time}. Accuracy is key in engineering!"
    elif "gsg" in user_input or "bootcamp" in user_input:
        return "Gaza Sky Geeks (GSG) is a leading tech hub. This Agent is part of their intensive AI Bootcamp 2026."
    elif "hello" in user_input or "hi" in user_input:
        return "Hello Ameen! How can I assist you with your technical tasks today?"
    else:
        generic_responses = [
            f"Interesting point about '{user_input}'. From a technical perspective, we could analyze this further.",
            f"I understand your query regarding '{user_input}'. I'm processing local context to give you the best insight.",
            "That's a valid technical question. Let me look into the simulation parameters for you."
        ]
        return random.choice(generic_responses)


current_history = st.session_state.all_chats[st.session_state.current_chat_id]
for message in current_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    with st.chat_message("user"):
        st.write(prompt)
    current_history.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        status_placeholder = st.empty()
        with status_placeholder.status("Analyzing and processing...", expanded=True):
            time.sleep(1.2)
            st.write("Checking local database...")
            time.sleep(0.5)
            st.write("Synthesizing response...")
        status_placeholder.empty()

        response = get_smart_response(prompt)
        placeholder = st.empty()
        full_res = ""

        for word in response.split():
            full_res += word + " "
            time.sleep(0.06)
            placeholder.markdown(full_res + "▌")
        placeholder.markdown(full_res)

    current_history.append({"role": "assistant", "content": full_res})