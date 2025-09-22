
import streamlit as st
from src.medical_chatbot import build_index, retrieve, extract_entities
st.set_page_config(page_title="Medical QA Chatbot", layout="centered")
st.title("Task 3 - Medical Q&A Chatbot (Demo)")

st.markdown("Add .txt medical documents into the `data/` folder or use the sample files. Click 'Build index' to index documents. Then ask questions to retrieve relevant answers.")

if st.button("Build index from data/"):
    n = build_index()
    if n==0:
        st.warning("No text files found in data/. Add sample .txt files first.")
    else:
        st.success(f"Indexed {n} documents.")

query = st.text_input("Enter your medical question:")
k = st.slider("Top K results", 1, 5, 3)
if st.button("Search"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        results = retrieve(query, top_k=k)
        if not results:
            st.info("No index found or no documents indexed.")
        else:
            for r in results:
                st.write("**Source:**", r['source'], "| **Score:**", round(r['score'],3))
                st.write(r['text'])
                st.write("---")
            ents = extract_entities(' '.join([r['text'] for r in results]))
            st.subheader("Detected Medical Entities")
            if ents:
                st.write(ents)
            else:
                st.write("No medical entities detected from the basic keyword list.")
