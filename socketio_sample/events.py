"""Socket.IO event handlers."""

from __future__ import annotations

from datetime import datetime, timezone

from flask import current_app, request
from flask_socketio import emit

from socketio_sample.extensions import socketio

MESSAGE_EVENT = "chat_message"
TICKER_STATUS_EVENT = "ticker_status"
MAX_MESSAGE_LENGTH = 1000


@socketio.on("send_message")
def on_send_message(data: dict) -> None:
    """Broadcast a client's message to every connected client, tagged with its session id."""
    text = str((data or {}).get("text", ""))[:MAX_MESSAGE_LENGTH]
    if not text:
        return
    socketio.emit(
        MESSAGE_EVENT,
        {
            "text": text,
            "sender": request.sid,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    )


@socketio.on("start_ticker")
def on_start_ticker() -> None:
    started = current_app.extensions["ticker"].start(started_by=request.sid)
    emit(TICKER_STATUS_EVENT, {"running": True, "changed": started})


@socketio.on("stop_ticker")
def on_stop_ticker() -> None:
    stopped = current_app.extensions["ticker"].stop()
    emit(TICKER_STATUS_EVENT, {"running": False, "changed": stopped})
