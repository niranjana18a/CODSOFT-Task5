from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load pretrained sentiment model
sentiment_model = pipeline("sentiment-analysis")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.json["text"]
    result = sentiment_model(text)[0]
    return jsonify({
        "label": result["label"],
        "score": round(float(result["score"]) * 100, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
