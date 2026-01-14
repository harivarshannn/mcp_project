from typing import List, Dict, Any

class ContextManager:
    def __init__(self, system_prompt: str):
        self.messages: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt}
        ]

    def add_user_message(self, content: str):
        self.messages.append({"role": "user", "content": content})

    def add_assistant_message(self, content: str):
        self.messages.append({"role": "assistant", "content": content})

    def add_tool_result(self, tool_name: str, result: Any):
        content = f"Tool '{tool_name}' returned: {result}"
        self.messages.append({"role": "user", "content": content})

    def get_messages(self) -> List[Dict[str, str]]:
        return self.messages
