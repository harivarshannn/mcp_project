import json
from typing import Dict

def format_final_output(decision: str, severity: str, explanation: str) -> Dict[str, str]:
    """
    Ensures the final output follows the required structure.
    """
    return {
        "final_decision": decision,
        "severity": severity,
        "explanation": explanation
    }
