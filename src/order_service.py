from src.event_bus import EventBus


class OrderService:
    """Handles business actions related to store orders"""

    def __init__(self, bus: EventBus) -> None:
        """Bind centralized event bus instance"""
        self.bus = bus

    def create_order(self, order_id: int, total: float) -> None:
        """Create a new order and emit event"""
        payload = {"order_id": order_id, "total": total, "status": "created"}
        self.bus.emit("order.created", payload)

    def pay_order(self, order_id: int) -> None:
        """Mark existing order as paid and emit event"""
        payload = {"order_id": order_id, "status": "paid"}
        self.bus.emit("order.paid", payload)
