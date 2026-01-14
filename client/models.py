from pydantic import BaseModel
from typing import List, Optional, Any, Dict

# Generic payload wrapper if needed, but for now we define specific inputs
# to validate before sending.

class DetectEventPayload(BaseModel):
    source: str
    signal: str
    location: str

class ClassifySeverityPayload(BaseModel):
    event_type: str
    confidence: float
    time: str
    location_type: str

class SendAlertPayload(BaseModel):
    severity: str
    channels: List[str]
    recipients: List[str]
    message: str
