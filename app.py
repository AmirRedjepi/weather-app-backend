from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

# Load the environment variables (your API key)
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Initialize Flask
app = Flask(__name__)
CORS(app)

#Home Route
@app.route("/")
def home():
    return "Weather API is running! 🌦️"

#Weather Route
@app.route("/weather", methods=["GET"])
def get_weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "City name is required"}), 400

    # OpenWeatherMap API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        return jsonify({"error": "City not found"}), 404

    data = response.json()

    #Clean & Return Data
    result = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"].capitalize(),
        "icon": data["weather"][0]["icon"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
    }

    return jsonify(result)

#Run the app
if __name__ == "__main__":
    app.run(debug=True)
