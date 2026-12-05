
import logging
import os

def setup_logger(name, script_file, filename="debug.log"):
    log_path = os.path.join(
        os.path.dirname(os.path.abspath(script_file)),
        filename
    )

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Avoid adding duplicate handlers
    if not logger.handlers:
        handler = logging.FileHandler(log_path, mode="w")
        handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger
