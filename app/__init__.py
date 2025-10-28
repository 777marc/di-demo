from flask import Flask

def create_app(container=None):
    """App factory that accepts an optional DI container.

    If `container` is None, a default Container is created and used.
    The container is stored on `app.extensions['di_container']` so routes
    and other parts of the app can access it.
    """
    # lazy import to avoid circular imports at import time
    from .container import Container
    from . import routes

    app = Flask(__name__)

    if container is None:
        container = Container()  # create default wiring

    # store container on extensions so it's accessible across the app
    app.extensions = getattr(app, 'extensions', {})
    app.extensions['di_container'] = container

    # register routes
    app.register_blueprint(routes.bp)

    return app
