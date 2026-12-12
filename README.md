# Flask-SocketIO Sample

[![CI](https://github.com/francoparodi/flask_socketio_sample/actions/workflows/ci.yml/badge.svg)](https://github.com/francoparodi/flask_socketio_sample/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A minimal, tested reference for real-time communication with
[Flask-SocketIO](https://flask-socketio.readthedocs.io/) using the application
factory pattern. It shows two common patterns:

1. **Client → server → all clients**: a message sent by one browser is
   broadcast to every connected browser, tagged with the sender's session id.
2. **Server-initiated push**: a single background task, started and stopped by
   any client, emits a `tick` event every second to everybody.

## Socket.IO events

| Direction        | Event           | Payload                                         |
| ---------------- | --------------- | ----------------------------------------------- |
| client → server  | `send_message`  | `{ "text": str }`                               |
| server → clients | `chat_message`  | `{ "text", "sender", "timestamp" }`             |
| client → server  | `start_ticker`  | –                                               |
| client → server  | `stop_ticker`   | –                                               |
| server → client  | `ticker_status` | `{ "running": bool, "changed": bool }`          |
| server → clients | `tick`          | `{ "count", "startedBy", "timestamp" }`         |

Timestamps are ISO 8601 strings in UTC.

## Design notes

- The background task is owned by a `Ticker` object stored in
  `app.extensions`, not by module-level globals. Start/stop are guarded by a
  lock, so two clients pressing *Start* at the same time still get a single
  task.
- The task waits on a `threading.Event` between ticks, so `stop()` returns
  immediately instead of waiting for the next interval.
- `socketio.start_background_task` keeps the code independent of the async
  mode (threading, eventlet or gevent).
- Handlers are registered before `socketio.init_app`, so creating several
  application instances (as the test suite does) works correctly.

## Getting started

Requires Python 3.10 or later.

```sh
git clone https://github.com/francoparodi/flask_socketio_sample.git
cd flask_socketio_sample
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python wsgi.py               # http://127.0.0.1:5000
```

Open the page in two browser tabs to see the broadcast in action.

### Production

Flask-SocketIO requires a single worker process; the threaded worker handles
WebSocket connections through `simple-websocket`:

```sh
pip install -e ".[prod]"
SECRET_KEY=change-me gunicorn -k gthread --threads 50 -w 1 -b 0.0.0.0:8080 wsgi:app
```

| Variable        | Default | Description                         |
| --------------- | ------- | ----------------------------------- |
| `SECRET_KEY`    | random  | Flask secret key.                   |
| `TICK_INTERVAL` | `1`     | Seconds between two `tick` events.  |

## Development

```sh
pre-commit install   # Ruff lint/format and basic hygiene checks on each commit
pytest --cov         # run the test suite with coverage
```

## Project layout

```
socketio_sample/
├── __init__.py      # application factory
├── config.py        # configuration
├── events.py        # Socket.IO handlers
├── extensions.py    # SocketIO instance
├── ticker.py        # background task
├── views.py         # HTTP routes
├── static/
└── templates/
tests/
```

## License

Released under the [MIT License](LICENSE).
