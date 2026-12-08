from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "currency-mcp",
    host="127.0.0.1",
    port=3336
)

# Simulated exchange rates relative to USD
RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "MAD": 10.0,
    "GBP": 0.79
}


@server.tool()
def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
) -> float:
    """Convert an amount using simulated exchange rates."""

    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in RATES or to_currency not in RATES:
        raise ValueError("Unsupported currency")

    amount_in_usd = amount / RATES[from_currency]

    converted_amount = amount_in_usd * RATES[to_currency]

    return round(converted_amount, 2)


if __name__ == "__main__":
    server.run(transport="streamable-http")