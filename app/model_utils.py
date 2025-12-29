# model_utils.py
import joblib
from preprocess import preprocess

# Load model and vectorizer only once
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def predict_sentiment(tweet: str) -> str:
    clean_text = preprocess(tweet)
    vector = vectorizer.transform([clean_text])
    prediction = model.predict(vector)[0]
    return prediction
