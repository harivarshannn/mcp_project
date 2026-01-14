from fastapi import FastAPI
import os
from dotenv import load_dotenv

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), ".env")
print(f"Loading .env from: {env_path}")
load_dotenv(env_path)
print(f"GMAIL_ADDRESS loaded: {'Yes' if os.getenv('GMAIL_ADDRESS') else 'No'}")

from app.tools.detect import detect_event_tool
from app.tools.classify import classify_severity_tool
from app.tools.alert import send_alert_tool
from app.models.schemas import DetectEventInput, DetectEventOutput, ClassifySeverityInput, ClassifySeverityOutput, SendAlertInput, SendAlertOutput

app = FastAPI(title="Smart Emergency Alert MCP Server")

@app.post("/tools/detect_event", response_model=DetectEventOutput)
def detect_event(input_data: DetectEventInput):
    """
    Detect the type of emergency event from raw signals.
    """
    return detect_event_tool(input_data)

@app.post("/tools/classify_severity", response_model=ClassifySeverityOutput)
def classify_severity(input_data: ClassifySeverityInput):
    """
    Classify severity and urgency based on event context.
    """
    return classify_severity_tool(input_data)

@app.post("/tools/send_alert", response_model=SendAlertOutput)
def send_alert(input_data: SendAlertInput):
    """
    Send emergency alerts via selected channels.
    """
    return send_alert_tool(input_data)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
