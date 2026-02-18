from flask import Flask, render_template, request
from model import predict_crop

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        rainfall = float(request.form["rainfall"])
        temperature = float(request.form["temperature"])
        fertilizer = float(request.form["fertilizer"])

        result = predict_crop(rainfall, temperature, fertilizer)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
