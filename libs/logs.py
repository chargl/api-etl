from logging import getLogger as _getLogger, StreamHandler, Formatter, Logger

from config import LOG_LEVEL

def getLogger(name: str) -> Logger:
    """
    TODO
    """
    formatter = Formatter('%(asctime)s | %(name)-15s | %(levelname)-8s | %(message)s')
    stream_handler = StreamHandler()
    stream_handler.setFormatter(formatter)
    logger = _getLogger(name)
    logger.handlers.clear()
    logger.filters.clear()
    logger.addHandler(stream_handler)
    logger.setLevel(LOG_LEVEL)
    logger.propagate = False
    return logger