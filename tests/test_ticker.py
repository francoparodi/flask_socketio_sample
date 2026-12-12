import threading
import time

from socketio_sample.ticker import Ticker


class FakeSocketIO:
    """Record emitted events and run background tasks on plain threads."""

    def __init__(self):
        self.emitted = []

    def emit(self, event, data):
        self.emitted.append((event, data))

    def start_background_task(self, target):
        thread = threading.Thread(target=target, daemon=True)
        thread.start()
        return thread


def test_ticker_emits_until_stopped():
    sio = FakeSocketIO()
    ticker = Ticker(sio, interval=0.01)

    assert ticker.start("sid-1")
    time.sleep(0.05)
    assert ticker.stop()

    count = len(sio.emitted)
    assert count > 0
    assert all(event == "tick" for event, _ in sio.emitted)
    assert sio.emitted[0][1]["startedBy"] == "sid-1"

    time.sleep(0.03)
    assert len(sio.emitted) == count, "ticker kept emitting after stop()"


def test_stop_returns_quickly_even_with_long_interval():
    ticker = Ticker(FakeSocketIO(), interval=60)
    ticker.start("sid")
    started = time.monotonic()
    ticker.stop()
    assert time.monotonic() - started < 1


def test_stop_when_not_running():
    assert Ticker(FakeSocketIO()).stop() is False
