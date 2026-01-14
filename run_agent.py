import os
import json
from client.mcp_client import MCPClient
from agent.agent import EmergencyAgent

def main():
    # 1. Setup MCP Client (Assumes server is running at localhost:8000)
    mcp_client = MCPClient("http://localhost:8000")
    
    # 2. Initialize Agent
    agent = EmergencyAgent(mcp_client)
    
    # 3. Sample Emergency Scenario
    scenario = {
        "description": "Black smoke coming from the kitchen window. I smell burning plastic.",
        "location": "Apt 4B, 123 Maple St",
        "time": "2024-10-27T18:30:00Z",
        "location_type": "Residential"
    }
    
    print("=== STARTING AI AGENT EMERGENCY PROTOCOL ===")
    print(f"Scenario: {scenario['description']}")
    
    # 4. Run Agent
    final_output = agent.run(**scenario)
    
    print("\n" + "="*40)
    print("FINAL AGENT DECISION:")
    print(json.dumps(final_output, indent=2))
    print("="*40)

if __name__ == "__main__":
    main()
