from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "calculator-mcp",
    host="127.0.0.1",
    port=3337
)


@server.tool()
def calculate(
    a: float,
    b: float,
    operation: str
) -> float:
    """
    Perform an arithmetic operation.
    Supported operations: add, subtract,
    multiply, divide.
    """

    operation = operation.lower()

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

    else:
        raise ValueError("Unsupported operation")


if __name__ == "__main__":
    server.run(transport="streamable-http")