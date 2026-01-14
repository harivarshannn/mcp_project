from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

# Check if we need Enums or just strings. The prompt uses specific string values in logic rules,
# so Enums are safer but strings are allowed. Let's use Enums for output correctness.

class EventType(str, Enum):
    FIRE = "FIRE"
    GAS_LEAK = "GAS_LEAK"
    UNKNOWN = "UNKNOWN"

class Severity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class Urgency(str, Enum):
    NORMAL = "NORMAL"
    URGENT = "URGENT"
    IMMEDIATE = "IMMEDIATE"

class AlertStatus(str, Enum):
    SENT = "SENT"
    FAILED = "FAILED"

# --- Detect Event ---

class DetectEventInput(BaseModel):
    source: str
    signal: str
    location: str

class DetectEventOutput(BaseModel):
    event_type: EventType
    confidence: float

# --- Classify Severity ---

class ClassifySeverityInput(BaseModel):
    event_type: str  # Can take string and validate against Enum logic or just pass through
    confidence: float
    time: str
    location_type: str

class ClassifySeverityOutput(BaseModel):
    severity: Severity
    urgency: Urgency

# --- Send Alert ---

class SendAlertInput(BaseModel):
    severity: str
    channels: List[str]  # SMS, EMAIL, WHATSAPP
    recipients: List[str]
    message: str

class SendAlertOutput(BaseModel):
    status: AlertStatus
