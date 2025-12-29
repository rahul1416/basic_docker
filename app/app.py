# app.py
import streamlit as st
from model_utils import predict_sentiment

st.set_page_config(page_title="Twitter Sentiment Classifier", page_icon="🐦")

st.title("🐦 Twitter Sentiment Analyzer")
st.text("Classify tweets into Positive, Negative, or Neutral using Logistic Regression and TF-IDF.")

tweet_input = st.text_area("Enter a Tweet:", placeholder="What's happening?")

if st.button("Analyze Sentiment"):
    if not tweet_input.strip():
        st.warning("Please enter a tweet before submitting.")
    else:
        sentiment = predict_sentiment(tweet_input)

        if sentiment.lower() == "positive":
            st.success("Sentiment: 👍 Positive")
        elif sentiment.lower() == "negative":
            st.error("Sentiment: 👎 Negative")
        else:
            st.info(f"Sentiment: 😐 {sentiment}")
