"""Flask-SocketIO sample: request/response messaging and a server-side ticker."""

from __future__ import annotations

from flask import Flask

# `events` registers its Socket.IO handlers on import; it must be imported
# before `socketio.init_app` so they are attached to every app instance.
from socketio_sample import events, views  # noqa: F401
from socketio_sample.config import Config
from socketio_sample.extensions import socketio
from socketio_sample.ticker import Ticker

__version__ = "1.0.0"


def create_app(config: type[Config] = Config) -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config)

    socketio.init_app(app)
    app.extensions["ticker"] = Ticker(socketio, interval=app.config["TICK_INTERVAL"])
    app.register_blueprint(views.bp)
    return app
