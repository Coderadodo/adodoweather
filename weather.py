from dotenv import load_dotenv
from pprint import pprint
import requests
import os

# Load environment variables from .env
load_dotenv()
def get_current_weather(city="Benin City"):
    """
    Fetch current weather data for a given city.
    """

    api_key = os.getenv("API_KEY")

    if not api_key:
        raise ValueError("API_KEY not found")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city,"appid": api_key,"units":"metric"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.HTTPError:
        return {
            "error": "HTTP Error",
            "message": response.json().get("message", "Unknown error")
        }

    except requests.exceptions.ConnectionError:
        return {
            "error": "Connection Error",
            "message": "Unable to connect to the weather service."
        }

    except requests.exceptions.Timeout:
        return {
            "error": "Timeout",
            "message": "The request timed out."
        }

    except requests.exceptions.RequestException as e:
        return {
            "error": "Request Error",
            "message": str(e)
        }
def main():
    print("\n*** Current Weather App ***\n")

    city = input("Enter a city name (Press Enter for Benin City): ").strip()

    if not city:
        city = "Benin City"

    weather_data = get_current_weather(city)

    if "error" in weather_data:
        print(f"\nError: {weather_data['message']}")
        return

    print(f"\nCurrent Weather in {weather_data['name']}")
    print("-" * 35)
    print(f"Temperature : {weather_data['main']['temp']}°C")
    print(f"Feels Like : {weather_data['main']['feels_like']}°C")
    print(f"Humidity    : {weather_data['main']['humidity']}%")
    print(f"Pressure    : {weather_data['main']['pressure']} hPa")
    print(f"Condition   : {weather_data['weather'][0]['description'].title()}")
    print(f"Wind Speed  : {weather_data['wind']['speed']} m/s")
    print("\nFull API Response:\n")
    pprint(weather_data)
if __name__ == "__main__":
    main()