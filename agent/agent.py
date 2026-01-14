import json
import httpx
from typing import Dict, Any, Optional
from client.mcp_client import MCPClient
from agent.prompts import LLAMA_CONFIG, SYSTEM_PROMPT, TASK_PROMPT_TEMPLATE
from agent.context import ContextManager
from agent.output import format_final_output

class EmergencyAgent:
    def __init__(self, mcp_client: MCPClient):
        self.client = mcp_client
        self.context = ContextManager(SYSTEM_PROMPT)

    def _call_llm(self) -> str:
        payload = {
            "model": LLAMA_CONFIG["model"],
            "messages": self.context.get_messages(),
            "temperature": LLAMA_CONFIG["temperature"],
            "max_tokens": LLAMA_CONFIG["max_tokens"],
            "stream": False
        }
        
        try:
            response = httpx.post(LLAMA_CONFIG["url"], json=payload, timeout=60.0)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except Exception as e:
            return f"{{\"error\": \"LLM call failed: {str(e)}\"}}"

    def run(self, description: str, location: str, time: str, location_type: str) -> Dict[str, Any]:
        # 1. Initial Task
        user_input = TASK_PROMPT_TEMPLATE.format(
            description=description,
            location=location,
            time=time,
            location_type=location_type
        )
        self.context.add_user_message(user_input)

        max_iterations = 5
        iteration = 0

        while iteration < max_iterations:
            iteration += 1
            print(f"\n--- reasoning Iteration {iteration} ---")
            
            # 2. Get LLM response
            llm_output = self._call_llm()
            print(f"LLM Output: {llm_output}")
            
            # Add to context
            self.context.add_assistant_message(llm_output)

            # 3. Check for genuine system/Ollama errors in the response
            # Only trigger if the output is ONLY an error message, not a tool call containing error context
            if '"error":' in llm_output and '"tool":' not in llm_output and '"final_decision":' not in llm_output:
                 return format_final_output(
                    "LLM Server Error", "UNKNOWN", f"The local LLM server returned an error: {llm_output}"
                )

            # 4. Parse output
            try:
                # Strip markdown code fences
                cleaned_output = llm_output.strip()
                if cleaned_output.startswith("```"):
                    # Remove ```json or ``` at start
                    cleaned_output = cleaned_output.split("\n", 1)[1] if "\n" in cleaned_output else cleaned_output[3:]
                if cleaned_output.endswith("```"):
                    cleaned_output = cleaned_output.rsplit("\n", 1)[0] if "\n" in cleaned_output else cleaned_output[:-3]
                cleaned_output = cleaned_output.strip()
                
                # Find the first JSON block in the output
                start_idx = cleaned_output.find('{')
                if start_idx == -1:
                    raise ValueError("No JSON found in LLM output")
                
                # Iteratively try to parse until we find a valid object
                content = None
                for i in range(len(cleaned_output), start_idx, -1):
                    try:
                        content = json.loads(cleaned_output[start_idx:i])
                        break
                    except json.JSONDecodeError:
                        continue
                
                if content is None:
                    raise ValueError("Could not extract a valid JSON object")

            except Exception as e:
                return format_final_output(
                    "Parsing Error", "UNKNOWN", f"Failed to parse LLM response: {str(e)}. Raw output: {llm_output[:100]}..."
                )

            # 5. Find Tool Call or Final Decision (handle nesting)
            found_tool = None
            found_decision = None

            def search_json(data):
                nonlocal found_tool, found_decision
                if isinstance(data, dict):
                    if "tool" in data and "parameters" in data:
                        found_tool = data
                        return
                    if "final_decision" in data:
                        found_decision = data
                        return
                    for v in data.values():
                        search_json(v)
                elif isinstance(data, list):
                    for item in data:
                        search_json(item)

            search_json(content)

            if found_tool:
                tool_name = found_tool["tool"]
                params = found_tool.get("parameters", {})
                
                # Auto-complete missing parameters for classify_severity
                if tool_name == "classify_severity":
                    # Extract from previous tool results and initial scenario
                    if "confidence" not in params:
                        # Look for detect_event result in context
                        for msg in self.context.get_messages():
                            if "'event_type':" in msg["content"] and "'confidence':" in msg["content"]:
                                import re
                                conf_match = re.search(r"'confidence': ([\d.]+)", msg["content"])
                                if conf_match:
                                    params["confidence"] = float(conf_match.group(1))
                                    break
                    
                    if "location_type" not in params:
                        # Extract from initial user message
                        for msg in self.context.get_messages():
                            if "Location Type:" in msg["content"]:
                                import re
                                loc_match = re.search(r"Location Type: (\w+)", msg["content"])
                                if loc_match:
                                    params["location_type"] = loc_match.group(1)
                                    break
                    
                    if "time" not in params:
                        # Extract from initial user message or use current
                        for msg in self.context.get_messages():
                            if "Time:" in msg["content"]:
                                import re
                                time_match = re.search(r"Time: ([^\n]+)", msg["content"])
                                if time_match:
                                    params["time"] = time_match.group(1).strip()
                                    break
                
                print(f"Calling Tool: {tool_name} with {params}")
                
                try:
                    result = self.client.call_tool(tool_name, params)
                    print(f"Tool Result: {result}")
                    self.context.add_tool_result(tool_name, result)
                except Exception as e:
                    error_msg = f"Tool execution error: {str(e)}"
                    print(error_msg)
                    self.context.add_tool_result(tool_name, {"error": error_msg})
            
            elif found_decision:
                # MANDATORY CHECK: Ensure tool results are in the context messages
                messages = self.context.get_messages()
                tool_results = [m for m in messages if m["role"] == "user" and "returned:" in m["content"]]
                
                if len(tool_results) < 2:
                    print("Agent tried to skip tools. Enforcing workflow...")
                    self.context.add_user_message("ERROR: You must call 'detect_event' and 'classify_severity' and receive their ACTUAL results before making a final decision. One tool per turn.")
                    continue

                return format_final_output(
                    str(found_decision["final_decision"]),
                    found_decision.get("severity", "UNKNOWN"),
                    found_decision.get("explanation", "")
                )
            else:
                return format_final_output(
                    "Incomplete reasoning", "UNKNOWN", "LLM provided neither tool call nor final decision."
                )

        return format_final_output(
            "Max iterations reached", "UNKNOWN", "The agent failed to reach a decision within the iteration limit."
        )
