#802 — Flask App Crashes if City Not Found
from flask import Flask, request

app = Flask(__name__)

@app.route("/weather")
def weather():
    city = request.args.get("city")
    if not city:
        return "City parameter is required.", 404
    return f"Sunny in {city}"
