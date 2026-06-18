import asyncio
from fastmcp import Client


async def main():
    # 1. Point the client to your running server
    print("Connecting to your MCP server...")
    client = Client("http://localhost:8000/mcp")

    # 2. Open the connection and run the tool safely
    async with client:
        print("Sending numbers 40 and 2...")
        result = await client.call_tool("add_numbers", {"a": 40, "b": 2})

        print("\n--- Server Response ---")
        print(result)


# Run the async code loop
if __name__ == "__main__":
    asyncio.run(main())
