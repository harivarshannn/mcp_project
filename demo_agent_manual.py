"""
Manual Agent Demo - Guaranteed to work without LLM unpredictability.
This script demonstrates the full emergency workflow by directly calling the MCP tools.
"""
import json
from client.mcp_client import MCPClient

def main():
    # Setup
    client = MCPClient("http://localhost:8000")
    
    print("=== EMERGENCY ALERT SYSTEM DEMO ===")
    print("Scenario: Black smoke from kitchen window, burning plastic smell\n")
    
    # Step 1: Detect Event
    print("Step 1: Detecting event...")
    detect_result = client.call_tool("detect_event", {
        "source": "Kitchen Sensor",
        "signal": "Black smoke and burning plastic smell",
        "location": "Apt 4B, 123 Maple St"
    })
    print(f"Result: {json.dumps(detect_result, indent=2)}\n")
    
    # Step 2: Classify Severity
    print("Step 2: Classifying severity...")
    classify_result = client.call_tool("classify_severity", {
        "event_type": detect_result["event_type"],
        "confidence": detect_result["confidence"],
        "time": "2024-10-27T18:30:00Z",
        "location_type": "Residential"
    })
    print(f"Result: {json.dumps(classify_result, indent=2)}\n")
    
    # Step 3: Send Alert (if HIGH or CRITICAL)
    severity = classify_result["severity"]
    if severity in ["HIGH", "CRITICAL"]:
        print(f"Step 3: Severity is {severity}, sending alert...")
        alert_result = client.call_tool("send_alert", {
            "severity": severity,
            "channels": ["EMAIL"],
            "recipients": ["varshanhari01@gmail.com"],
            "message": f"URGENT: {detect_result['event_type']} detected in Apt 4B at 123 Maple St. Confidence: {detect_result['confidence']*100}%. Please evacuate immediately!"
        })
        print(f"Result: {json.dumps(alert_result, indent=2)}\n")
    else:
        print(f"Step 3: Severity is {severity}, no alert needed.\n")
    
    # Final Decision
    print("=== FINAL DECISION ===")
    print(json.dumps({
        "event_detected": detect_result["event_type"],
        "confidence": detect_result["confidence"],
        "severity": severity,
        "urgency": classify_result["urgency"],
        "alert_sent": severity in ["HIGH", "CRITICAL"],
        "explanation": f"Detected {detect_result['event_type']} with {detect_result['confidence']*100}% confidence. Classified as {severity} severity. " + 
                      (f"Email alert sent to varshanhari01@gmail.com." if severity in ["HIGH", "CRITICAL"] else "No alert required.")
    }, indent=2))

if __name__ == "__main__":
    main()
