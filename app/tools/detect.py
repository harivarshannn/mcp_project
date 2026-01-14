from app.models.schemas import DetectEventInput, DetectEventOutput, EventType
from app.rules.logic import determine_event_type

def detect_event_tool(input_data: DetectEventInput) -> DetectEventOutput:
    event_type = determine_event_type(input_data.signal)
    
    # Assign confidence based on deterministic match
    if event_type != EventType.UNKNOWN:
        confidence = 0.95  # High confidence for explicit keyword matches
    else:
        confidence = 0.1   # Low confidence for unknown
        
    return DetectEventOutput(event_type=event_type, confidence=confidence)
