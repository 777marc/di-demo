"""WSGI entrypoint for the application used by gunicorn in Docker.

This exposes a module-level `app` object that gunicorn can import.
"""
from app import create_app


app = create_app()
