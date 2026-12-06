# 04 · AI Chatbot: Streamlit + LLM API

**Goal:** a ChatGPT-style web chat that streams answers from Claude (Anthropic) or OpenAI, with an editable system prompt.

## Before you start

You need an API key from **one** provider:
- Anthropic: https://console.anthropic.com
- OpenAI: https://platform.openai.com

API calls are paid per use (a few rupees for a practice session). Set a spending limit in the console.

## Step-by-step build

1. **Keep secrets out of code.** Copy `.env.example` to `.env`, paste your key, and load it with `python-dotenv`. `.env` is in `.gitignore`, so it never reaches GitHub.
2. **Build the page**: `st.title()`, a sidebar with the provider choice and a system prompt box.
3. **Store chat history in `st.session_state.messages`.** Streamlit reruns the whole script on every click, so normal variables would be lost.
4. **Redraw history** on every run with `st.chat_message()`.
5. **Read user input** with `st.chat_input()` and append it to history.
6. **Call the LLM with the full history** so it remembers the conversation, and stream the reply with `st.write_stream()`.
7. **Show API errors in the UI** (wrong key, no credit, wrong model name) instead of crashing.

## Run it

```bash
cp .env.example .env      # Windows: copy .env.example .env
streamlit run app.py
```

Your browser opens at http://localhost:8501.

Model names change often. If you get a "model not found" error, set `ANTHROPIC_MODEL` or `OPENAI_MODEL` in `.env` to a model your console lists.

## Level up

1. Add a "persona" dropdown (Python tutor, interview coach, SQL helper) that swaps the system prompt.
2. Let users upload a `.txt` file and ask questions about it.
3. Show token usage and estimated cost per message.
