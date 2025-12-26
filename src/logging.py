import sys

from loguru import logger

from .log_context import request_id_var


class RequestIdFilter:
    def __call__(self, record):
        record["extra"]["request_id"] = request_id_var.get()
        return True


def format_log(record):
    rid = record["extra"].get("request_id")
    rid_part = f"<magenta>[{rid}]</magenta> " if rid else ""

    return (
        f"<green>{record['time']:YYYY-MM-DD HH:mm:ss}</green> | "
        f"<level>{record['level']:<5}</level> | "
        f"{rid_part}"
        f"{record['message']}"
        "\n"
    )


def setup_logging() -> None:
    logger.remove()

    logger.add(
        sys.stdout,
        level="DEBUG",
        format=format_log,
        filter=RequestIdFilter(),
    )
