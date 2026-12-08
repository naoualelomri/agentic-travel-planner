from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "travel-search-mcp",
    host="127.0.0.1",
    port=3334
)

DESTINATIONS = {
    "barcelona": [
        "Visit the Sagrada Familia",
        "Explore Park Guell",
        "Walk along La Rambla",
        "Relax at Barceloneta Beach"
    ],
    "paris": [
        "Visit the Eiffel Tower",
        "Explore the Louvre Museum",
        "Walk along the Seine"
    ],
    "marrakech": [
        "Explore Jemaa el-Fnaa",
        "Visit Jardin Majorelle",
        "Discover the Medina"
    ]
}


@server.tool()
def search_destination(destination: str) -> list[str]:
    """Find tourist attractions and activities for a destination."""

    return DESTINATIONS.get(
        destination.strip().lower(),
        ["No activities found for this destination."]
    )


if __name__ == "__main__":
    server.run(transport="streamable-http")