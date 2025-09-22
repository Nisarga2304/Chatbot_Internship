
# Task 5 - Sentiment-Aware Chatbot

## Overview
This project implements a sentiment-aware chatbot that detects user sentiment and adjusts responses accordingly.
It uses a simple pipeline that prefers Hugging Face sentiment pipeline when available, otherwise falls back to TextBlob.

## Run
1. Create virtual env and install dependencies:
   pip install -r requirements.txt
2. Run the Streamlit app:
   streamlit run ui/app.py

## Contents
- src/: sentiment analysis code
- ui/: Streamlit interface (ui/app.py)
- notebooks/: evaluation notebook
- data/: sample texts for testing
- saved_model/: placeholder for any saved models
