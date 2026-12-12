"""WSGI entry point, e.g. ``gunicorn -k gthread --threads 50 -w 1 wsgi:app``."""

from socketio_sample import create_app
from socketio_sample.extensions import socketio

app = create_app()

if __name__ == "__main__":
    # Development server only; use gunicorn in production (see README).
    socketio.run(app, debug=True, allow_unsafe_werkzeug=True)
