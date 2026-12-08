from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "budget-tools",
    host="127.0.0.1",
    port=3333
)

@server.tool()
def estimate_budget(destination: str, days: int) -> float:
    """Estimate travel budget in USD."""
    base_cost = 100
    return float(base_cost * days)


if __name__ == "__main__":
    server.run(transport="streamable-http")