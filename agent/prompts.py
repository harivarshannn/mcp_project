LLAMA_CONFIG = {
    # RECOMMENDED: Use llama3.1 (4.9GB) or llama3.2 (2GB) for better instruction following
    # If you have GPU memory issues, try: "llama3.2:1b" or use OpenAI/Anthropic API
    "model": "llama3.1",  # Using llama3.1 for best results
    "url": "http://localhost:11434/v1/chat/completions",
    "temperature": 0.1,  # Lower temperature for more deterministic output
    "max_tokens": 256  # Reduced to force concise responses
}

SYSTEM_PROMPT = """Emergency Reasoning Agent. Output ONE JSON object only.

Step 1 output: {"tool": "detect_event", "parameters": {"source": "...", "signal": "...", "location": "..."}}
Step 2 output: {"tool": "classify_severity", "parameters": {"event_type": "...", "confidence": 0.95, "time": "...", "location_type": "..."}}
Step 3 output: {"tool": "send_alert", "parameters": {"severity": "...", "channels": ["EMAIL"], "recipients": ["varshanhari01@gmail.com"], "message": "..."}}
Step 4 output: {"final_decision": "...", "severity": "...", "explanation": "..."}

classify_severity REQUIRES: event_type, confidence, time, location_type
send_alert recipients: ["varshanhari01@gmail.com"]

OUTPUT ONLY ONE JSON OBJECT. NO MARKDOWN. NO COMMENTS.
"""

TASK_PROMPT_TEMPLATE = """Emergency Situation:
Description: {description}
Location: {location}
Time: {time}
Location Type: {location_type}

Analyze this situation and proceed with the emergency protocol.
"""
