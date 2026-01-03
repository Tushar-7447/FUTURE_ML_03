import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Customer Support Chatbot")
st.write("Ask your queries related to orders, refunds, login, payments, etc.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Send message to Rasa REST API
    url = "http://localhost:5005/webhooks/rest/webhook"
    payload = {"sender": "user", "message": user_input}

    try:
        response = requests.post(url, json=payload)
        bot_messages = response.json()

        # ---------------- SAFE RESPONSE HANDLING ----------------
        if isinstance(bot_messages, list):
            for bot_msg in bot_messages:
                if isinstance(bot_msg, dict):
                    bot_text = bot_msg.get("text", "")
                else:
                    bot_text = str(bot_msg)

                if bot_text:
                    st.session_state.messages.append(
                        {"role": "assistant", "content": bot_text}
                    )
                    with st.chat_message("assistant"):
                        st.markdown(bot_text)

        else:
            # fallback if response is not list
            bot_text = str(bot_messages)
            st.session_state.messages.append(
                {"role": "assistant", "content": bot_text}
            )
            with st.chat_message("assistant"):
                st.markdown(bot_text)

    except Exception as e:
        st.error(f"Error connecting to chatbot: {e}")