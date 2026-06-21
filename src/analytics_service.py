from typing import Any, Dict


class AnalyticsService:
    """Tracks counts of created and paid orders"""

    def __init__(self) -> None:
        """Initialize metrics counter dictionary"""
        self.metrics: Dict[str, int] = {
            "orders_created": 0,
            "orders_paid": 0
        }

    def track_metrics(self, event_name: str, data: Any) -> None:
        """Increment specific counters depending on event names"""
        if event_name == "order.created":
            self.metrics["orders_created"] += 1
        elif event_name == "order.paid":
            self.metrics["orders_paid"] += 1
        print(f"[Analytics] Updated state metrics: {self.metrics}")
        