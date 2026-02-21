from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        temp = float(request.form.get("temp"))
        humidity = float(request.form.get("humidity"))

        # Simple prediction logic (example)
        if temp > 30 and humidity > 70:
            result = "High chance of Rain 🌧"
        elif temp > 35:
            result = "Hot Weather ☀"
        else:
            result = "Normal Weather 🌤"

        return render_template("index.html", prediction=result)

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)