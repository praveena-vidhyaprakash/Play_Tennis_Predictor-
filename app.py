from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")
encoders = joblib.load("encoder.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        try:
            outlook = request.form["outlook"]
            temp = request.form["temperature"]
            humidity = request.form["humidity"]
            wind = request.form["wind"]

            data = {
                "Outlook": encoders["Outlook"].transform([outlook])[0],
                "Temperature": encoders["Temperature"].transform([temp])[0],
                "Humidity": encoders["Humidity"].transform([humidity])[0],
                "Wind": encoders["Wind"].transform([wind])[0]
            }

            df = pd.DataFrame([data])
            pred = model.predict(df)[0]
            result = encoders["PlayTennis"].inverse_transform([pred])[0]

            prediction = f"Play Tennis: {result}"
        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
