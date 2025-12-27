#! /usr/bin/env python
# -*- coding: UTF-8 -*-
import logging
from typing import Any, Dict

from conf.config import Config

uvicorn_log_config: Dict[str, Any] = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "()": "uvicorn.logging.DefaultFormatter",
            "fmt": "%(asctime)s %(levelname)s %(message)s",
            "use_colors": None,
        },
        "access": {
            "()": "uvicorn.logging.AccessFormatter",
            "fmt": '%(asctime)s %(levelprefix)s %(client_addr)s - "%(request_line)s" %(status_code)s',  # noqa: E501
        },
    },
    "handlers": {
        "default": {
            "formatter": "default",
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stderr",
        },
        "access": {
            "formatter": "access",
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stdout",
        },
        "file": {
            "formatter": "default",
            "class": "logging.handlers.TimedRotatingFileHandler",
            "filename": Config.LOG.LOG_DIR + "/xxx_backend.log",
            "when": "D",
            "level": "INFO",
        },
    },
    "loggers": {
        "uvicorn": {"handlers": ["default"], "level": "INFO", "propagate": False},
        "uvicorn.error": {"handlers": ["file"], "level": "INFO"},
        "uvicorn.access": {
            "handlers": ["access", "file"],
            "level": "INFO",
            "propagate": False,
        },
        "sqlalchemy.engine.Engine": {"handlers": ["file"], "level": "INFO"},
    },
}
logging.basicConfig(level=logging.INFO)
INFO = logging.getLogger("uvicorn.info").info
WARN = logging.getLogger("uvicorn.warn").warning
ERROR = logging.getLogger("uvicorn.error").error
