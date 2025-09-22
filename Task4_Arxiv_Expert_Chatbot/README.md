# Task 4 - arXiv Expert Chatbot (Computer Science subset)

## Overview
This project provides a sample implementation of an expert-domain chatbot that indexes research paper texts (title+abstract)
and retrieves relevant papers for a user query. It uses sentence-transformers for embeddings and a simple FAISS-like retrieval.

## Run
1. Install dependencies:
   pip install -r requirements.txt
2. Place sample paper text files in data/ (sample files included).
3. Build index and run UI:
   streamlit run ui/app.py

## Contents
- src/: retrieval code
- ui/: Streamlit app
- notebooks/: demo notebook
- data/: sample paper texts
- saved_model/: stores index file after building
