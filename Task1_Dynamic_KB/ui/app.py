
import streamlit as st
from src.chatbot import build_index, retrieve, add_document
import os

st.title("Task1 - Dynamic Knowledge Base Chatbot")

if st.button("Build index from data/"):
    build_index()
    st.success("Index built.")

uploaded = st.file_uploader("Upload a .txt file", type=['txt'])
if uploaded is not None:
    path = os.path.join('data', uploaded.name)
    with open(path, 'wb') as f:
        f.write(uploaded.getbuffer())
    add_document(path)
    st.success("Document added to KB.")

q = st.text_input("Ask a question:")
if st.button("Retrieve"):
    if q.strip():
        answers = retrieve(q)
        if answers:
            for a in answers:
                st.write("-", a)
        else:
            st.write("No answers (build index or add documents).")
