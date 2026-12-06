"""
Project 02 - Weather App using live APIs
Learn: HTTP requests, JSON, query parameters, error handling, command-line arguments.

Uses Open-Meteo (https://open-meteo.com) - free, no API key needed.

Run:  python weather.py                 (uses the default city below)
      python weather.py "Mumbai"
      python weather.py "London" --days 5
"""

import argparse
import sys

import requests

# Change the default city and forecast length here
DEFAULT_CITY = "New Delhi"
DEFAULT_DAYS = 3  # Open-Meteo allows 1 to 16

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# WMO weather codes -> readable text (subset of the full list)
WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Rime fog", 51: "Light drizzle", 53: "Drizzle", 55: "Heavy drizzle",
    61: "Light rain", 63: "Rain", 65: "Heavy rain", 71: "Light snow", 73: "Snow",
    75: "Heavy snow", 80: "Rain showers", 81: "Heavy showers", 82: "Violent showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Severe thunderstorm",
}


def get_coordinates(city):
    """Step 1: turn a city name into latitude/longitude."""
    resp = requests.get(GEOCODE_URL, params={"name": city, "count": 1}, timeout=10)
    resp.raise_for_status()
    results = resp.json().get("results")
    if not results:
        raise ValueError(f"City '{city}' not found.")
    place = results[0]
    return place["latitude"], place["longitude"], f"{place['name']}, {place.get('country', '')}"


def get_weather(lat, lon, days):
    """Step 2: fetch current weather + daily forecast for those coordinates."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
        "forecast_days": days,
        "timezone": "auto",
    }
    resp = requests.get(FORECAST_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


def describe(code):
    return WEATHER_CODES.get(code, f"Code {code}")


def print_report(place, data):
    now = data["current"]
    print(f"\nWeather for {place}")
    print("-" * 40)
    print(f"Now:        {now['temperature_2m']} °C, {describe(now['weather_code'])}")
    print(f"Humidity:   {now['relative_humidity_2m']} %")
    print(f"Wind:       {now['wind_speed_10m']} km/h")

    daily = data["daily"]
    print("\nForecast")
    for i, day in enumerate(daily["time"]):
        print(
            f"  {day}: {daily['temperature_2m_min'][i]}–{daily['temperature_2m_max'][i]} °C, "
            f"{describe(daily['weather_code'][i])}, rain chance {daily['precipitation_probability_max'][i]}%"
        )


def main():
    parser = argparse.ArgumentParser(description="Live weather from Open-Meteo")
    parser.add_argument("city", nargs="?", default=DEFAULT_CITY)
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS)
    args = parser.parse_args()

    try:
        lat, lon, place = get_coordinates(args.city)
        data = get_weather(lat, lon, args.days)
        print_report(place, data)
    except ValueError as err:
        print("Error:", err)
        sys.exit(1)
    except requests.RequestException as err:
        print("Network/API error:", err)
        sys.exit(1)


if __name__ == "__main__":
    main()
