import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

STUDENT_N = int(os.getenv("STUDENT_N", "3"))
app = FastAPI(title=f"Notification Service N{STUDENT_N}")

USER_PROFILE_SERVICE_URL = "http://users-service:8000"
NOTIFICATIONS = []


class AlertRequest(BaseModel):
    user_id: int
    message: str
    channel: str = "email"


@app.post("/send-alert")
def send_alert(alert: AlertRequest):
    try:
        resp = requests.get(
            f"{USER_PROFILE_SERVICE_URL}/users/{alert.user_id}/contact",
            timeout=5,
        )
    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail="User Profile Service is unavailable",
        )

    if resp.status_code == 404:
        raise HTTPException(status_code=404, detail="User not found")
    if resp.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail="Failed to fetch user contact data",
        )

    contact_data = resp.json()
    recipient = (
        contact_data.get("phone")
        if alert.channel == "sms"
        else contact_data.get("email")
    )

    record = {
        "id": len(NOTIFICATIONS) + 1,
        "user_id": alert.user_id,
        "recipient": recipient,
        "channel": alert.channel,
        "message": alert.message,
        "status": "Sent",
    }
    NOTIFICATIONS.append(record)
    return {"student_id": STUDENT_N, "notification": record}


@app.get("/history")
def get_history():
    return {"student_id": STUDENT_N, "history": NOTIFICATIONS}
