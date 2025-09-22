
import streamlit as st
from src.sentiment import analyze_sentiment

st.set_page_config(page_title="Sentiment Chatbot", layout="centered")
st.title("Task5 - Sentiment-Aware Chatbot")

st.markdown("Enter a message and the chatbot will detect sentiment and respond appropriately.")

user_input = st.text_input("You:", "")

if st.button("Analyze"):
    if not user_input.strip():
        st.warning("Please enter some text.")
    else:
        sentiment, score = analyze_sentiment(user_input)
        st.write("**Detected Sentiment:**", sentiment, f"(score: {score:.2f})")
        if sentiment == 'positive':
            st.success("Bot: That's wonderful to hear! 😊 How can I help further?")
        elif sentiment == 'negative':
            st.error("Bot: I'm sorry you're feeling this way. Would you like to talk about it or get resources?")
        else:
            st.info("Bot: I see. Tell me more or ask a question.")
