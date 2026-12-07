import logging


def setup_logger(name, filename=None):
    logger = logging.getLogger(name)

    # Let the root logger handle levels and output
    logger.setLevel(logging.NOTSET)
    logger.handlers.clear()
    logger.propagate = True

    return logger