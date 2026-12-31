"""VERSION 1: basic AI storyteller. Run with:  streamlit run app.py"""
import json
from pathlib import Path

import streamlit as st

from config import MODEL, VERSION
from llm_utils import generate
from logger import log_event, save_story
from prompts import build_messages

WORLD = json.loads(Path("test_prompts.json").read_text(encoding="utf-8"))["world"]

st.set_page_config(page_title="Storytelling Assistant V1", page_icon="📖")
st.title("📖 AI Storytelling Assistant")
st.caption(f"Version 1: basic prompt (baseline). Model: {MODEL}")

if "passages" not in st.session_state:
    st.session_state.passages = []

with st.sidebar:
    st.header("Story setup")
    genre = st.selectbox("Genre", ["Fantasy", "Mystery", "Science fiction", "Adventure", "Horror"])
    length = st.slider("Words per passage", 100, 400, 200, 50)
    characters = st.text_area("Characters", WORLD["characters"], height=140)
    setting = st.text_input("Setting", WORLD["setting"])
    facts = st.text_area("World details (one per line)", "\n".join(WORLD["facts"]), height=170)

action = st.text_input("What happens? (your idea or action)",
                       placeholder="Example: I walk through the foggy market looking for Elin.")
col1, col2 = st.columns(2)
start = col1.button("Start new story")
cont = col2.button("Continue story")


def run(history):
    inputs = {"genre": genre, "characters": characters, "setting": setting,
              "facts": facts, "length": length}
    messages = build_messages(inputs, history, action)
    try:
        with st.spinner("The AI is writing... this can take 10 to 60 seconds."):
            text, secs = generate(messages, temperature=0.8, length_words=length)
    except Exception as e:
        st.error(f"Could not reach the AI model. Is Ollama running? Details: {e}")
        return
    st.session_state.passages.append(text)
    log_event(VERSION, {"turn": len(st.session_state.passages), "action": action,
                        "messages": messages, "output": text, "seconds": secs})


if start or cont:
    if not action.strip():
        st.warning("Please type an idea or action first.")
    elif start:
        st.session_state.passages = []
        run([])
    elif not st.session_state.passages:
        st.warning("Start a story first, then continue it.")
    else:
        run(list(st.session_state.passages))

for i, p in enumerate(st.session_state.passages, 1):
    st.markdown(f"**Part {i}**")
    st.write(p)
    st.divider()

if st.session_state.passages:
    full = "\n\n".join(st.session_state.passages)
    st.download_button("Download story (.txt)", full, file_name="story_v1.txt")
    if st.button("Save copy in outputs folder"):
        st.success(f"Saved: {save_story(VERSION, st.session_state.passages)}")
