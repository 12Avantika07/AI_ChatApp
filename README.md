# 🌌 EchoTalk Stateful — Memory Vault (Stateful Chatbot)

MirAI School of Technology — Virtual Summer Internship 2026
Assignment 3: The Memory Vault (Stateful Chatbot)

## What this app does

A Streamlit chatbot that talks to you as different personalities (Tony Stark,
Batman, Sherlock Holmes, etc.) using the Google Gemini API. Unlike the earlier
version, this app now **remembers the full conversation** across reruns using
`st.session_state`, instead of forgetting everything every time you send a
message or change a sidebar option.

## Features (Assignment Tasks)

- **Task 1 — Initialize the Memory Vault**: `st.session_state.messages` is
  created once as an empty list and persists across reruns.
- **Task 2 — Render Chat History**: every past message is redrawn on each
  rerun using `st.chat_message()`.
- **Task 3 — Chat Input UI**: the old `st.text_area` + `st.button("SEND")`
  combo is replaced with `st.chat_input()` using the walrus operator.
- **Task 4 — Save Messages to Memory**: both the user's message and the AI's
  reply are appended to `st.session_state.messages` as
  `{"role": ..., "content": ...}` dictionaries.

## Setup

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**
   Create a `.env` file in the same folder as `app.py`:

   ```
   api_key=YOUR_GEMINI_API_KEY_HERE
   ```

   Get a free key from [Google AI Studio](https://aistudio.google.com/apikey).

3. **Run the app**
   ```bash
   streamlit run app.py
   ```

## How to use

1. Enter your name in the sidebar.
2. Pick an AI personality from the dropdown.
3. Type a message in the chat box at the bottom and hit Enter.
4. Keep chatting — previous messages stay on screen, and switching the
   personality dropdown will **not** wipe your chat history.

## Files

| File               | Purpose                                                  |
| ------------------ | -------------------------------------------------------- |
| `app.py`           | Main Streamlit application                               |
| `requirements.txt` | Python dependencies                                      |
| `.env`             | Your Gemini API key (create this yourself, not included) |

## Notes

- Model used: `gemini-flash-latest` (auto-points to the current stable Flash
  model, so it won't break if Google deprecates a specific version).
- If you see a `404 NOT_FOUND` model error, it means Google has retired that
  model for new accounts — check [ai.google.dev/gemini-api/docs/models](https://ai.google.dev/gemini-api/docs/models)
  for the current model name and update the `model=` value in `app.py`.
