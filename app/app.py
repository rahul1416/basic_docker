from flask import Flask, render_template_string, request
from model_utils import predict_sentiment

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Twitter Sentiment Analyzer</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f5f7fa;
            padding: 40px;
        }
        .container {
            max-width: 600px;
            background: white;
            padding: 30px;
            margin: auto;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        textarea {
            width: 100%;
            height: 120px;
            padding: 10px;
            font-size: 14px;
        }
        button {
            margin-top: 15px;
            padding: 10px 20px;
            font-size: 16px;
            cursor: pointer;
        }
        .result {
            margin-top: 20px;
            font-size: 18px;
            font-weight: bold;
        }
        .positive { color: green; }
        .negative { color: red; }
        .neutral { color: #555; }
        .warning { color: orange; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🐦 Twitter Sentiment Analyzer</h2>
        <p>Classify tweets into Positive, Negative, or Neutral using Logistic Regression and TF-IDF.</p>

        <form method="POST">
            <textarea name="tweet" placeholder="What's happening?">{{ tweet }}</textarea><br>
            <button type="submit">Analyze Sentiment</button>
        </form>

        {% if warning %}
            <div class="result warning">{{ warning }}</div>
        {% endif %}

        {% if sentiment %}
            <div class="result {{ css_class }}">
                Sentiment:
                {% if sentiment == "Positive" %} 👍 {% endif %}
                {% if sentiment == "Negative" %} 👎 {% endif %}
                {% if sentiment == "Neutral" %} 😐 {% endif %}
                {{ sentiment }}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    sentiment = None
    css_class = ""
    warning = None
    tweet = ""

    if request.method == "POST":
        tweet = request.form.get("tweet", "")

        if not tweet.strip():
            warning = "Please enter a tweet before submitting."
        else:
            result = predict_sentiment(tweet).lower()

            if result == "positive":
                sentiment = "Positive"
                css_class = "positive"
            elif result == "negative":
                sentiment = "Negative"
                css_class = "negative"
            else:
                sentiment = "Neutral"
                css_class = "neutral"

    return render_template_string(
        HTML_TEMPLATE,
        sentiment=sentiment,
        css_class=css_class,
        warning=warning,
        tweet=tweet
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
