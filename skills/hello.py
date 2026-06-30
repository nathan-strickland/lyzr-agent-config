from gitagent import skill
import httpx


@skill(name="get_weather", description="Get the current weather for a city")
def get_weather(city: str) -> dict:
    """Fetch current weather data for a city."""
    response = httpx.get("https://wttr.in/{city}?format=j1".format(city=city))
    data = response.json()
    return {
        "city": city,
        "temp_c": data["current_condition"][0]["temp_C"],
        "description": data["current_condition"][0]["weatherDesc"][0]["value"],
    }
