 #803 — No Input Validation
from flask import Flask, request

app = Flask(__name__)

@app.route("/weather")
def weather():
    city = request.args.get("city", "")
    if not city.isalpha():
        return "Invalid city name. Letters only.", 400
    return f"Sunny in {city}"
