"""Application configuration, overridable through environment variables."""

import os
import secrets


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))

    # Seconds between two messages emitted by the background ticker.
    TICK_INTERVAL = float(os.environ.get("TICK_INTERVAL", "1"))


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test"
    TICK_INTERVAL = 0.01
