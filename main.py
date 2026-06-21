import time
from typing import Any
from src.analytics_service import AnalyticsService
from src.event_bus import EventBus
from src.notification_service import email_sender, sms_sender
from src.order_service import OrderService


def global_logger(event_name: str, data: Any) -> None:
    """Log any incoming system event for diagnostics"""
    print(f"[System Log] Event tracked -> {event_name}: {data}")


def main() -> None:
    """Setup components, register subscriptions, and run simulation workflows"""
    print("=== STARTING PURE PYTHON EDA SIMULATION ===")
    
    bus = EventBus(log_file="events.log")
    analytics = AnalyticsService()
    order_service = OrderService(bus)

    bus.subscribe("user.*", email_sender)
    bus.subscribe("user.*", global_logger)
    
    bus.subscribe("order.created", email_sender)
    bus.subscribe("order.paid", sms_sender)
    
    bus.subscribe("*", analytics.track_metrics)
    bus.subscribe("*", global_logger)

    print("\n--- Triggering User Events (Wildcard Check) ---")
    bus.emit("user.registered", {"user_id": 42, "email": "free@kpi.ua"})
    bus.emit("user.deleted", {"user_id": 42})

    print("\n--- Triggering Order Actions (Shop Simulation) ---")
    order_service.create_order(order_id=777, total=2500.0)
    order_service.pay_order(order_id=777)

    time.sleep(1)

    print("\n=== STARTING LEVEL 3: HISTORY EVENT REPLAY ===")
    replay_bus = EventBus(log_file="replay.log")
    replay_bus.subscribe("*", global_logger)
    
    print("--- Replaying recorded sequences from events.log ---")
    replay_bus.replay_from_file("events.log")

    time.sleep(1)
    print("\n=== SIMULATION COMPLETED CLEANLY ===")


if __name__ == "__main__":
    main()
    