import requests


def get_city():
    """Get and validate city name from the user."""
    while True:
        city = input("Enter your city: ").strip()

        if city:
            return city
        if not city:
            print("City is required")
        

    return city


def get_request(url, parameters=None, timeout=5):
    """Make a GET request and handle common network errors."""

    try:
        response = requests.get(
            url,
            params=parameters,
            timeout=timeout
        )

        if response.status_code != 200:
            print(f"Error: HTTP {response.status_code}")
            return None

        return response

    except requests.exceptions.Timeout:
        print("The request timed out")
        return None

    except requests.exceptions.ConnectionError:
        print("A connection error occurred")
        return None

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        return None


def get_coordinates(city):
    """Convert a city name into latitude and longitude."""

    url = "https://geocoding-api.open-meteo.com/v1/search"

    parameters = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = get_request(url, parameters)

    if not response:
        return None

    data = response.json()

    # API couldn't find the city
    if "results" not in data:
        print("City not found")
        return None

    location = data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    return latitude, longitude


def get_weather(latitude, longitude):
    """Get current weather using coordinates."""

    url = "https://api.open-meteo.com/v1/forecast"

    parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,weather_code"
        
    }

    response = get_request(url, parameters)

    if not response:
        return None

    data = response.json()

    return data


def display_weather(city, weather):
    WEATHER_CODES = {
        0: "Clear sky (Sun)",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Foggy",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Heavy drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        95: "Thunderstorm"
    }

   
    """Display selected weather information."""

    current = weather["current"]

    temperature = current["temperature_2m"]
    wind_speed = current["wind_speed_10m"]
    code=current["weather_code"]
    condition=WEATHER_CODES.get(code,"unknown waether condition")

    print("\n==========================")
    print("       WEATHER CLI")
    print("==========================")

    print(f"City: {city}")
    print(f"Temperature: {temperature} °C")
    print(f"Wind Speed: {wind_speed} km/h")
    print(f"condition: {condition}")


def main():

    city = get_city()

    if not city:
        return

    coordinates = get_coordinates(city)

    if not coordinates:
        return

    latitude, longitude = coordinates

    weather = get_weather(latitude, longitude)

    if not weather:
        return

    display_weather(city, weather)


if __name__ == "__main__":
    main()