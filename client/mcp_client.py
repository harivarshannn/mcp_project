import httpx
from typing import Any, Dict
from client.tool_registry import ToolRegistry
from client.errors import MCPNetworkError, MCPToolError

class MCPClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.registry = ToolRegistry()

    def call_tool(self, tool_name: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        tool_def = self.registry.get_tool(tool_name)
        if not tool_def:
            raise MCPToolError(f"Tool '{tool_name}' not found in registry.")

        # Validate payload locally
        try:
            validated_payload = tool_def.model(**payload)
        except Exception as e:
            raise MCPToolError(f"Invalid payload for tool '{tool_name}': {e}")

        endpoint = f"{self.base_url}{tool_def.endpoint}"
        
        try:
            response = httpx.post(endpoint, json=validated_payload.model_dump(), timeout=10.0)
        except httpx.RequestError as e:
            raise MCPNetworkError(f"Network error calling '{tool_name}': {e}")

        if response.status_code != 200:
            raise MCPToolError(f"Tool '{tool_name}' failed with status {response.status_code}: {response.text}")

        return response.json()
