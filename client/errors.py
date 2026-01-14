class MCPClientError(Exception):
    """Base exception for MCP Client errors."""
    pass

class MCPNetworkError(MCPClientError):
    """Raised when network communication with the MCP server fails."""
    pass

class MCPToolError(MCPClientError):
    """Raised when the MCP tool returns an error or invalid response."""
    pass
