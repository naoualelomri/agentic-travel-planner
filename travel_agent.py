import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langchain.agents import create_agent


async def run_travel_agent(user_request: str):

    client = MultiServerMCPClient({
        "budget": {
            "url": "http://127.0.0.1:3333/mcp",
            "transport": "streamable_http"
        },
        "destination": {
            "url": "http://127.0.0.1:3334/mcp",
            "transport": "streamable_http"
        },
        "weather": {
            "url": "http://127.0.0.1:3335/mcp",
            "transport": "streamable_http"
        },
        "currency": {
            "url": "http://127.0.0.1:3336/mcp",
            "transport": "streamable_http"
        },
        "calculator": {
            "url": "http://127.0.0.1:3337/mcp",
            "transport": "streamable_http"
        }
    })

    tools = await client.get_tools()

    llm = ChatOllama(
        model="qwen3.5:2b",
        temperature=0
    )

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""
        You are a professional travel planning assistant.

        Use available tools when relevant.

        Use the budget tool for budget estimates.
        Use the destination tool to find activities.
        Use the weather tool to adapt activities.
        Use the currency tool for currency conversions.
        Use the calculator for explicit arithmetic.

        Do not call unnecessary tools.
        Do not invent tool results.
        Clearly indicate when data is simulated.

        Present the final travel plan using clear
        Markdown headings, lists and tables when relevant.
        """
    )

    response = await agent.ainvoke({
        "messages": [
            {
                "role": "user",
                "content": user_request
            }
        ]
    })

    return response


async def main():

    user_request = input("Describe your trip: ")

    response = await run_travel_agent(user_request)

    for message in response["messages"]:
        message.pretty_print()


if __name__ == "__main__":
    asyncio.run(main())