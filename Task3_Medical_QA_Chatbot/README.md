
# Task 3 - Medical Q&A Chatbot (MedQuAD)

## Overview
This project implements a Medical Q&A Chatbot using a retrieval-based approach with sentence-transformers and FAISS-style retrieval (numpy implementation here).
Place MedQuAD text files in the data/ folder or add .txt files and build the index from the UI.

## Run
1. Create virtual env and install dependencies:
   pip install -r requirements.txt
2. Build index and run Streamlit UI:
   streamlit run ui/app.py

## Contents
- src/ : core retrieval and entity extraction code
- ui/ : Streamlit interface (ui/app.py)
- notebooks/ : demo notebook showing indexing and queries
- data/ : place dataset files here (sample txt included)
- saved_model/ : stores index file after building
- screenshots/ : UI screenshots (placeholders)
