import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="🌌 VaultTalk Stateful",
    page_icon="🤖",
    layout="wide"
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("api_key")
)

# -----------------------------
# TASK 1: INITIALIZE THE MEMORY VAULT
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.title("🌌 VaultTalk Stateful")
    st.markdown("---")

    user_name = st.text_input("👤 Your Name")

    personality = st.selectbox(
        "Choose AI Personality",
        [
            "Helpful AI Assistant",
            "Tony Stark",
            "Batman",
            "Sherlock Holmes",
            "Albert Einstein",
            "Naruto Uzumaki",
            "Motivational Coach",
            "Funny Best Friend",
            "Strict Teacher",
            "Indian Uncle",
            "Salman Khan Fan",
            "Frustrated Indian Citizen"
        ]
    )

# -----------------------------
# MAIN PAGE
# -----------------------------
st.title("🌌 VaultTalk Stateful")
st.write("Talk with different personalities from across the multiverse using Gemini AI.")
st.markdown("---")

# -----------------------------
# TASK 2: RENDER THE CHAT HISTORY
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# -----------------------------
# TASK 3: UPGRADE THE INPUT UI
# -----------------------------
if user_message := st.chat_input("Say something..."):

    if user_name == "":
        st.error("Please enter your name in the sidebar first.")

    else:

        # -----------------------------
        # TASK 4: SAVE USER MESSAGE TO MEMORY
        # -----------------------------
        st.session_state.messages.append(
            {"role": "user", "content": user_message}
        )

        with st.chat_message("user"):
            st.write(user_message)

        prompt = f"""
You are acting as {personality}.

Stay completely in character.

User Name:
{user_name}

User Message:
{user_message}

Reply naturally.
"""

        with st.chat_message("assistant"):
            with st.spinner("Contacting Multiverse..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-flash-latest",
                        contents=prompt
                    )

                    st.write(response.text)

                    # -----------------------------
                    # TASK 4: SAVE AI RESPONSE TO MEMORY
                    # -----------------------------
                    st.session_state.messages.append(
                        {"role": "assistant", "content": response.text}
                    )

                except Exception as e:
                    st.error(f"Error : {e}")