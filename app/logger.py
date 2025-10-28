import logging
from logging import StreamHandler, Formatter


def make_logger(name: str = 'di_demo', level: int = logging.INFO):
    logger = logging.getLogger(name)
    logger.setLevel(level)
    if not logger.handlers:
        handler = StreamHandler()
        handler.setFormatter(Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s'))
        logger.addHandler(handler)
    return logger
