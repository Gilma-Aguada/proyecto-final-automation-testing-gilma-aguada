import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def obtener_logger(nombre: str = "qa_framework") -> logging.Logger:
    logger = logging.getLogger(nombre)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    Path("logs").mkdir(parents=True, exist_ok=True)

    formato = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    archivo = RotatingFileHandler(
        "logs/suite.log", maxBytes=1024 * 1024, backupCount=5, encoding="utf-8"
    )
    archivo.setFormatter(formato)

    consola = logging.StreamHandler()
    consola.setFormatter(formato)

    logger.addHandler(archivo)
    logger.addHandler(consola)
    logger.propagate = False
    return logger