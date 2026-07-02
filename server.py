from flask import Flask, render_template, request
from waitress import serve
from weather import get_current_weather
app = Flask(__name__)
@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")
@app.route("/weather")
def weather():
    # Get the city from the URL and remove extra spaces
    city = request.args.get("city", "").strip()
    # Use a default city if none is provided
    if not city:
        city = "Benin City"
    try:
        weather_data = get_current_weather(city)
    except Exception:
        return render_template(
            "error.html",
            message="Unable to retrieve weather data. Please try again later."
        ), 500

    # Check if the API returned an error
    if weather_data.get("cod") != 200:
        return render_template("city-not-found.html"), 404
    return render_template(
        "weather.html",
        title=weather_data["name"],
        status=weather_data["weather"][0]["description"].capitalize(),
        temp=f"{weather_data['main']['temp']:.1f}",
        feels_like=f"{weather_data['main']['feels_like']:.1f}",
    )
if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)

