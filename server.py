from fastmcp import FastMCP

# Initialize the FastMCP server
mcp = FastMCP("CalculatorServer")

# Expose a tool that the AI can call
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

if __name__ == "__main__":
    mcp.run(transport="http") 