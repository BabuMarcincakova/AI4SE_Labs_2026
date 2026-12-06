from mcp.server.fastmcp import FastMCP

mcp = FastMCP("addition-server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers and return their sum."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
