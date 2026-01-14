from typing import Dict, Type
from pydantic import BaseModel
from client.models import DetectEventPayload, ClassifySeverityPayload, SendAlertPayload

class ToolDefinition:
    def __init__(self, endpoint: str, model: Type[BaseModel]):
        self.endpoint = endpoint
        self.model = model

class ToolRegistry:
    TOOLS: Dict[str, ToolDefinition] = {
        "detect_event": ToolDefinition("/tools/detect_event", DetectEventPayload),
        "classify_severity": ToolDefinition("/tools/classify_severity", ClassifySeverityPayload),
        "send_alert": ToolDefinition("/tools/send_alert", SendAlertPayload),
    }

    @classmethod
    def get_tool(cls, name: str) -> ToolDefinition:
        return cls.TOOLS.get(name)
