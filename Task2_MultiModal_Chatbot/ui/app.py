import streamlit as st
from src.chatbot import chat_with_text, analyze_image
from PIL import Image

st.title("🧑‍💻 Multi-Modal Chatbot")

mode = st.radio("Choose input type:", ["Text", "Image"])

if mode == "Text":
    user_input = st.text_input("Enter your message:")
    if st.button("Send") and user_input:
        response = chat_with_text(user_input)
        st.write("🤖:", response)

elif mode == "Image":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png"])
    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Uploaded Image")
        if st.button("Analyze Image"):
            result = analyze_image(uploaded_file.name)
            st.write("🤖:", result)
