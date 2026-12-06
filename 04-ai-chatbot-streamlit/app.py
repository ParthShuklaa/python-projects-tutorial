"""
Project 04 - AI Chatbot with Streamlit + LLM API
Learn: web UI with Streamlit, session state, calling an LLM API, environment variables, streaming.

Setup:
  1. Copy .env.example to .env and paste ONE API key (Anthropic or OpenAI).
  2. streamlit run app.py
"""

import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Change these defaults to use a different model or personality
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
SYSTEM_PROMPT = "You are a friendly Python tutor. Explain simply and give short code examples."
MAX_TOKENS = 800  # longer answers = higher cost

st.set_page_config(page_title="Python Tutor Bot", page_icon="🤖")
st.title("🤖 Python Tutor Bot")

# ---------- Pick a provider based on which key is available ----------
providers = []
if os.getenv("ANTHROPIC_API_KEY"):
    providers.append("Anthropic (Claude)")
if os.getenv("OPENAI_API_KEY"):
    providers.append("OpenAI")

if not providers:
    st.error("No API key found. Copy .env.example to .env and add ANTHROPIC_API_KEY or OPENAI_API_KEY.")
    st.stop()

with st.sidebar:
    provider = st.radio("LLM provider", providers)
    system_prompt = st.text_area("System prompt", SYSTEM_PROMPT, height=120)
    if st.button("Clear chat"):
        st.session_state.messages = []

# ---------- Chat history lives in session_state (survives reruns) ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


def stream_anthropic(messages):
    import anthropic

    client = anthropic.Anthropic()
    with client.messages.stream(
        model=ANTHROPIC_MODEL, max_tokens=MAX_TOKENS, system=system_prompt, messages=messages
    ) as stream:
        for text in stream.text_stream:
            yield text


def stream_openai(messages):
    from openai import OpenAI

    client = OpenAI()
    stream = client.chat.completions.create(
        model=OPENAI_MODEL,
        max_tokens=MAX_TOKENS,
        messages=[{"role": "system", "content": system_prompt}] + messages,
        stream=True,
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


if prompt := st.chat_input("Ask me anything about Python..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            streamer = stream_anthropic if provider.startswith("Anthropic") else stream_openai
            reply = st.write_stream(streamer(st.session_state.messages))
        except Exception as err:  # show API errors (bad key, no credit, wrong model) in the UI
            reply = f"⚠️ API error: {err}"
            st.error(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
