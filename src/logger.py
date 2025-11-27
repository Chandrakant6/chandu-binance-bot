# src/logger.py
import logging
from logging.handlers import RotatingFileHandler

LOGFILE = "bot.log"

def get_logger(name=__name__):
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = RotatingFileHandler(LOGFILE, maxBytes=5_000_000, backupCount=3)
        fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)
    return logger
