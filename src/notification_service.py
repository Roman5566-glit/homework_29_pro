from typing import Any


def email_sender(event_name: str, data: Any) -> None:
    """Simulate sending an email notification"""
    print(f"[Email Service] Sending email for '{event_name}': {data}")


def sms_sender(event_name: str, data: Any) -> None:
    """Simulate sending an SMS notification"""
    print(f"[SMS Service] Sending SMS for '{event_name}': {data}")
    