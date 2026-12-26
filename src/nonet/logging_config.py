import logging


def configure_logging(level: int) -> None:
    logging.basicConfig(level=logging.INFO, force=True)
    logging.getLogger("nonet").setLevel(level)
