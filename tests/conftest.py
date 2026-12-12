import pytest

from socketio_sample import create_app
from socketio_sample.config import TestConfig
from socketio_sample.extensions import socketio


@pytest.fixture
def app():
    app = create_app(TestConfig)
    yield app
    app.extensions["ticker"].stop()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def make_socket_client(app, client):
    clients = []

    def factory():
        sio = socketio.test_client(app, flask_test_client=client)
        clients.append(sio)
        return sio

    yield factory
    for sio in clients:
        if sio.is_connected():
            sio.disconnect()


def received(sio, name):
    """Return the payloads of every ``name`` event received by ``sio``."""
    return [event["args"][0] for event in sio.get_received() if event["name"] == name]
