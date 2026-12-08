from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "weather-mcp",
    host="127.0.0.1",
    port=3335
)

WEATHER_DATA = {
    "barcelona": {
        "condition": "Sunny",
        "temperature": 24
    },
    "paris": {
        "condition": "Rainy",
        "temperature": 14
    },
    "marrakech": {
        "condition": "Hot and sunny",
        "temperature": 32
    }
}


@server.tool()
def get_weather(destination: str) -> dict:
    """Return simulated weather conditions for a destination."""

    return WEATHER_DATA.get(
        destination.strip().lower(),
        {"error": "Weather data unavailable"}
    )


if __name__ == "__main__":
    server.run(transport="streamable-http")