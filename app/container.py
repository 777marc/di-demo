"""A tiny dependency injection container.

This implements two provider types: SingletonProvider and FactoryProvider.
Providers are callables that return instances. The Container wires the
logger and data_service providers.
"""
from typing import Callable

from .logger import make_logger
from .services import DataService


class SingletonProvider:
    def __init__(self, factory: Callable):
        self._factory = factory
        self._instance = None

    def __call__(self):
        if self._instance is None:
            self._instance = self._factory()
        return self._instance


class FactoryProvider:
    def __init__(self, factory: Callable):
        self._factory = factory

    def __call__(self):
        return self._factory()


class Container:
    """Wires services used in the app.

    - `logger` is a singleton provider (one logger instance).
    - `data_service` is a factory provider returning a DataService wired with the logger.
    """
    def __init__(self):
        # logger is a singleton
        self.logger = SingletonProvider(lambda: make_logger())

        # data_service is a factory that creates a new DataService each call (could be singleton instead)
        self.data_service = FactoryProvider(lambda: DataService(logger=self.logger()))
