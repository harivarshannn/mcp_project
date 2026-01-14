from app.models.schemas import ClassifySeverityInput, ClassifySeverityOutput
from app.rules.logic import determine_severity_and_urgency

def classify_severity_tool(input_data: ClassifySeverityInput) -> ClassifySeverityOutput:
    severity, urgency = determine_severity_and_urgency(input_data.event_type, input_data.location_type)
    return ClassifySeverityOutput(severity=severity, urgency=urgency)
