import streamlit as st
from src.arxiv_retriever import build_index, retrieve
st.set_page_config(page_title='arXiv Expert Chatbot', layout='centered')
st.title("Task 4 - arXiv Expert Chatbot (Demo)")

st.markdown("Place sample paper text files in the data/ folder. Click 'Build index' then search queries.")

if st.button("Build index from data/"):
    n = build_index()
    if n==0:
        st.warning("No text files found in data/. Add sample .txt files first.")
    else:
        st.success(f"Indexed {n} documents.")

q = st.text_input("Search query:")
k = st.slider("Top K", 1, 10, 5)
if st.button("Search"):
    if not q.strip():
        st.warning("Please enter a query.")
    else:
        results = retrieve(q, top_k=k)
        if not results:
            st.info("No index found or no documents indexed.")
        else:
            for r in results:
                st.subheader(r['meta'])
                st.write("Score:", round(r['score'], 4))
                st.write(r['text'][:1000])
                st.write("---")
