# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-12

### Added
- `Ticker` class managing the shared background task with
  `socketio.start_background_task`, protected by a lock and stoppable without
  waiting for the next tick.
- Ticker status event so clients know whether a start/stop request changed
  anything.
- Test suite (pytest) for the HTTP route, Socket.IO events and the ticker.
- Tooling: `pyproject.toml`, Ruff (lint and format), pre-commit hooks,
  EditorConfig, GitHub Actions CI and Dependabot.

### Changed
- Package renamed from `flaskr` to `socketio_sample`.
- Upgraded to Flask 3 and Flask-SocketIO 5; dropped eventlet in favour of the
  threading async mode, served by gunicorn's `gthread` worker.
- Events renamed to descriptive names (`send_message`, `chat_message`,
  `start_ticker`, `stop_ticker`, `tick`) and timestamps sent in ISO 8601 UTC.
- Incoming messages are validated and truncated to 1000 characters; the client
  renders them as text, not HTML.
- Front end migrated to Bootstrap 5 and the Socket.IO 4 client; inline
  `onclick` handlers replaced with event listeners.
- Secret key read from the `SECRET_KEY` environment variable.

### Removed
- Unused dependencies (waitress, `pkg-resources`, ...) and editor settings.

## [0.1.0] - 2020-04-22

### Added
- First version: message round trip and a background daemon thread emitting
  to the clients.

[1.0.0]: https://github.com/francoparodi/flask_socketio_sample/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/francoparodi/flask_socketio_sample/releases/tag/v0.1.0
