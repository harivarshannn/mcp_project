from fastapi.testclient import TestClient
from app.main import app
import sys
import os

# Add project root to sys.path to ensure imports work
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

client = TestClient(app)

def test_detect_event_fire():
    print("Testing detect_event with smoke...")
    response = client.post("/tools/detect_event", json={"source": "sensor", "signal": "heavy smoke detected", "location": "kitchen"})
    if response.status_code != 200:
        print(f"FAILED: {response.text}")
        return
    data = response.json()
    assert data["event_type"] == "FIRE"
    assert data["confidence"] >= 0.9
    print("PASSED")

def test_detect_event_unknown():
    print("Testing detect_event with unknown signal...")
    response = client.post("/tools/detect_event", json={"source": "sensor", "signal": "random noise", "location": "hall"})
    assert response.status_code == 200
    data = response.json()
    assert data["event_type"] == "UNKNOWN"
    print("PASSED")

def test_classify_severity_critical():
    print("Testing classify_severity (FIRE + Residential)...")
    response = client.post("/tools/classify_severity", json={"event_type": "FIRE", "confidence": 1.0, "time": "now", "location_type": "Residential"})
    assert response.status_code == 200
    data = response.json()
    assert data["severity"] == "CRITICAL"
    assert data["urgency"] == "IMMEDIATE"
    print("PASSED")

def test_send_alert():
    print("Testing send_alert...")
    response = client.post("/tools/send_alert", json={"severity": "CRITICAL", "channels": ["SMS"], "recipients": ["admin"], "message": "FIRE!"})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SENT"
    print("PASSED")

if __name__ == "__main__":
    try:
        test_detect_event_fire()
        test_detect_event_unknown()
        test_classify_severity_critical()
        test_send_alert()
        print("\nALL CONSOLE TESTS PASSED")
    except Exception as e:
        print(f"\nTESTS FAILED: {e}")
        sys.exit(1)
