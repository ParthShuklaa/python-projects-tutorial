# 02 · Weather App: work with live APIs

**Goal:** type a city, get live weather and a forecast. Uses [Open-Meteo](https://open-meteo.com), which is free and needs **no API key**.

## Step-by-step build

1. **Explore the API in your browser first.** Open
   `https://geocoding-api.open-meteo.com/v1/search?name=Mumbai&count=1` and look at the JSON.
2. **Geocode the city** in `get_coordinates()`: `requests.get(url, params=..., timeout=10)`, then `resp.json()["results"][0]` gives latitude and longitude. Raise `ValueError` if there are no results.
3. **Fetch the forecast** in `get_weather()` with the `current` and `daily` fields you want.
4. **Translate weather codes** (numbers like `61`) into words with a dictionary.
5. **Print a clean report** with f-strings and `enumerate()` over the daily lists.
6. **Add `argparse`** so the city and number of days come from the command line.
7. **Handle failures**: `requests.RequestException` for network errors, `ValueError` for unknown cities.

## Run it

```bash
python weather.py                  # default city (change DEFAULT_CITY)
python weather.py "Bengaluru"
python weather.py "London" --days 5
```

```
Weather for Bengaluru, India
----------------------------------------
Now:        24.1 °C, Partly cloudy
Humidity:   61 %
Wind:       9.4 km/h
...
```

## Level up

1. Show temperatures in Fahrenheit with a `--units` flag (`temperature_unit=fahrenheit`).
2. Compare 3 cities side by side in one table.
3. Turn it into a web page with Streamlit (you'll learn Streamlit in project 04).
