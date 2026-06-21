import fnmatch
import json
import queue
import threading
from typing import Any, Callable, Dict, List


class EventBus:
    """Manages event subscriptions, asynchronous dispatching, and logging"""

    def __init__(self, log_file: str = "events.log"):
        """Initialize arrays, queues, and start background worker"""
        self.listeners: Dict[str, List[Callable]] = {}
        self.all_events_log: List[Dict[str, Any]] = []
        self.log_file = log_file
        self.queue: queue.Queue = queue.Queue()
        self._start_worker()

    def subscribe(self, event_pattern: str, callback: Callable) -> None:
        """Subscribe a listener to an event pattern"""
        if event_pattern not in self.listeners:
            self.listeners[event_pattern] = []
        self.listeners[event_pattern].append(callback)

    def unsubscribe(self, event_pattern: str, callback: Callable) -> None:
        """Unsubscribe a listener from an event pattern"""
        if event_pattern in self.listeners:
            try:
                self.listeners[event_pattern].remove(callback)
            except ValueError:
                pass

    def emit(self, event_name: str, data: Any) -> None:
        """Log event locally, write to file, and push to background queue"""
        event_record = {"event": event_name, "data": data}
        self.all_events_log.append(event_record)

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(event_record) + "\n")

        self.queue.put((event_name, data))

    def _start_worker(self) -> None:
        """Start background daemon thread for async event processing"""
        thread = threading.Thread(target=self._worker_loop, daemon=True)
        thread.start()

    def _worker_loop(self) -> None:
        """Process queued events sequentially without crashing"""
        while True:
            try:
                event_name, data = self.queue.get()
                for pattern, callbacks in self.listeners.items():
                    if fnmatch.fnmatch(event_name, pattern):
                        for callback in callbacks:
                            try:
                                callback(event_name, data)
                            except Exception as e:
                                print(f"[Error] Callback failed on {event_name}: {e}")
                self.queue.task_done()
            except Exception as e:
                print(f"[Fatal] Worker encountered error: {e}")

    def replay_from_file(self, filepath: str) -> None:
        """Read historical log file and re-emit all events"""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        record = json.loads(line)
                        self.emit(record["event"], record["data"])
        except FileNotFoundError:
            print(f"[Warning] History file '{filepath}' not found.")
            