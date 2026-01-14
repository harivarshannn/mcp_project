from app.models.schemas import SendAlertInput, SendAlertOutput
from app.services.notification import execute_alert

def send_alert_tool(input_data: SendAlertInput) -> SendAlertOutput:
    result = execute_alert(input_data.channels, input_data.recipients, input_data.message, severity=input_data.severity)
    return SendAlertOutput(status=result["status"])
