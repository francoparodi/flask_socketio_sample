import time

from tests.conftest import received


def test_message_is_broadcast_to_every_client(make_socket_client):
    alice, bob = make_socket_client(), make_socket_client()

    alice.emit("send_message", {"text": "hello"})

    for sio in (alice, bob):
        (message,) = received(sio, "chat_message")
        assert message["text"] == "hello"
        assert message["sender"]
        assert "timestamp" in message


def test_empty_message_is_ignored(make_socket_client):
    sio = make_socket_client()
    sio.emit("send_message", {"text": ""})
    sio.emit("send_message", None)
    assert received(sio, "chat_message") == []


def test_long_message_is_truncated(make_socket_client):
    sio = make_socket_client()
    sio.emit("send_message", {"text": "x" * 5000})
    (message,) = received(sio, "chat_message")
    assert len(message["text"]) == 1000


def test_ticker_start_and_stop(app, make_socket_client):
    sio = make_socket_client()

    sio.emit("start_ticker")
    time.sleep(0.1)
    sio.emit("stop_ticker")

    events = sio.get_received()
    statuses = [e["args"][0] for e in events if e["name"] == "ticker_status"]
    ticks = [e["args"][0] for e in events if e["name"] == "tick"]

    assert statuses == [{"running": True, "changed": True}, {"running": False, "changed": True}]
    assert ticks, "the ticker emitted nothing"
    assert [t["count"] for t in ticks] == list(range(1, len(ticks) + 1))
    assert not app.extensions["ticker"].running


def test_second_start_does_not_spawn_another_ticker(make_socket_client):
    sio = make_socket_client()
    sio.emit("start_ticker")
    sio.emit("start_ticker")
    sio.emit("stop_ticker")
    sio.emit("stop_ticker")

    statuses = received(sio, "ticker_status")
    assert [s["changed"] for s in statuses] == [True, False, True, False]
