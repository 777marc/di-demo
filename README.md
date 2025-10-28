# di-demo: Flask Dependency Injection Example

This is a minimal Flask application demonstrating a simple dependency injection pattern (a tiny DI container) with a logger and a data service used across the app.

Structure

- `app/` - application package
  - `__init__.py` - app factory
  - `routes.py` - HTTP routes using injected services
  - `services.py` - data service implementation
  - `logger.py` - logger factory
  - `container.py` - small DI container
- `run.py` - simple runner
- `tests/` - pytest tests

How it works

- The `Container` provides callable providers for components (singletons or factory providers).
- `create_app(container=None)` in `app/__init__.py` accepts an external container to make tests or different wiring easy.

Quickstart (Windows PowerShell)

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
# in another shell: curl http://127.0.0.1:5000/items
pytest -q
```

Notes

- The example uses a tiny homegrown container so there are no extra DI library dependencies. Swap in any DI framework later (for larger projects) and keep the `create_app(container=...)` pattern.

Docker

Build and run the app in Docker (image exposes port 8000 and uses gunicorn):

```powershell
# build image
docker build -t di-demo:latest .

# run container (maps port 8000 on host to container)
docker run --rm -p 8000:8000 di-demo:latest

# then open http://localhost:8000/items
```
