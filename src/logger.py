import logging
import sys
from typing import Any, Dict

try:
    import orjson as json
except Exception:
    import json

from colorlog import ColoredFormatter
from .config import get_settings

class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: Dict[str, Any] = {
            "level": record.levelname,
            "time": self.formatTime(record, datefmt="%Y-%m-%dT%H:%M:%S"),
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(payload).decode() if hasattr(json, "dumps") and json.__name__ == "orjson" else json.dumps(payload)

def setup_logger() -> logging.Logger:
    settings = get_settings()
    logger = logging.getLogger("bot")
    if logger.handlers:
        return logger

    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logger.setLevel(level)

    console = logging.StreamHandler(sys.stdout)
    console.setLevel(level)
    console.setFormatter(ColoredFormatter(
        "%(log_color)s%(levelname)-8s%(reset)s %(message)s",
        log_colors={
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'bold_red',
        },
    ))

    file_h = logging.FileHandler(settings.log_file)
    file_h.setLevel(logging.DEBUG)
    file_h.setFormatter(JsonFormatter())

    logger.addHandler(console)
    logger.addHandler(file_h)
    logger.debug("Logger initialized")
    return logger
