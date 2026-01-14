from app.models.schemas import EventType, Severity, Urgency

def determine_event_type(signal: str) -> EventType:
    signal_lower = signal.lower()
    if "smoke" in signal_lower:
        return EventType.FIRE
    elif "gas" in signal_lower:
        return EventType.GAS_LEAK
    else:
        return EventType.UNKNOWN

def determine_severity_and_urgency(event_type: str, location_type: str) -> tuple[Severity, Urgency]:
    # Logic:
    # FIRE + Residential → CRITICAL + IMMEDIATE
    # GAS_LEAK → HIGH + URGENT
    # Else → MEDIUM + NORMAL
    
    # Ensure event_type is handled as string or Enum value
    if event_type == EventType.FIRE and location_type.lower() == "residential":
        return Severity.CRITICAL, Urgency.IMMEDIATE
    elif event_type == EventType.GAS_LEAK:
        return Severity.HIGH, Urgency.URGENT
    else:
        return Severity.MEDIUM, Urgency.NORMAL
