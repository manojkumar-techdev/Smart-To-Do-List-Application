
# imports the "request" library
import requests

# function for getting weather status using API
def get_weather_status():

    # public API - Open-Meteo weather API for weather information
    url = "https://api.open-meteo.com/v1/forecast"

    # defines parameter to get information from API
    params = {
        "latitude": 52.52,
        "longitude": 13.41,
        "current": "temperature_2m"
    }

    # try block for exception handling
    try:
        response = requests.get( # send API request
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json() # convert response into JSON

        temperature = data["current"]["temperature_2m"]
        return f"Current temperature: {temperature}°C"

    # exception handling - catching errors related to HTTP requestes
    except requests.RequestException as error:
        return f"Weather service is unavailable right now: {error}"

    # exception handling - catching keyError and valueError
    except (KeyError, ValueError):
        return "Cannot read weather information."