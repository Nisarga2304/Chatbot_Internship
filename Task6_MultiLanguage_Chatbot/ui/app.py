
import streamlit as st
from src.multilingual import respond, detect_language
st.title("Task6 - Multilingual Chatbot (Demo)")

q = st.text_input("Enter your message:")
if st.button("Send"):
    if not q.strip():
        st.warning("Please enter a message.")
    else:
        reply, lang = respond(q)
        st.write("Detected language:", lang)
        st.write("Bot reply:", reply)
