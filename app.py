from flask import Flask, render_template, request, jsonify
from model import predict_play

app = Flask(__name__)

map_val = {
    "Sunny": 2, "Overcast": 0, "Rain": 1,
    "Hot": 1, "Mild": 2, "Cool": 0,
    "High": 0, "Normal": 1,
    "Weak": 1, "Strong": 0
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    result = predict_play(
        map_val[data["outlook"]],
        map_val[data["temperature"]],
        map_val[data["humidity"]],
        map_val[data["wind"]]
    )
    return jsonify({"result": result})

app.run(debug=True)
