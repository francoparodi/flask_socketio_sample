"""A background task that periodically broadcasts a message to every client."""

from __future__ import annotations

import threading
from datetime import datetime, timezone

from flask_socketio import SocketIO

TICK_EVENT = "tick"


class Ticker:
    """Start and stop a single background task shared by all clients.

    ``start`` and ``stop`` may be called concurrently by different client
    handlers, so the running state is protected by a lock. The task is
    created with ``socketio.start_background_task`` so it works with every
    async mode supported by Flask-SocketIO.
    """

    def __init__(self, socketio: SocketIO, interval: float = 1.0) -> None:
        self._socketio = socketio
        self._interval = interval
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._task = None
        self._started_by: str | None = None

    @property
    def running(self) -> bool:
        with self._lock:
            return self._task is not None

    def start(self, started_by: str) -> bool:
        """Start the ticker; return ``False`` if it was already running."""
        with self._lock:
            if self._task is not None:
                return False
            self._stop.clear()
            self._started_by = started_by
            self._task = self._socketio.start_background_task(self._run)
            return True

    def stop(self) -> bool:
        """Stop the ticker and wait for it to exit; return ``False`` if it was not running."""
        with self._lock:
            task, self._task = self._task, None
        if task is None:
            return False
        self._stop.set()
        task.join()
        return True

    def _run(self) -> None:
        count = 0
        while not self._stop.is_set():
            count += 1
            self._socketio.emit(
                TICK_EVENT,
                {
                    "count": count,
                    "startedBy": self._started_by,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                },
            )
            # Event.wait returns early when stop() is called.
            self._stop.wait(self._interval)
