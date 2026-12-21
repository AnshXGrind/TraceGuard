"""Logging configuration for TraceGuard."""

import logging


def configure_logging(level: str) -> None:
    """Configure the root application logger."""

    numeric_level = getattr(logging, level.upper(), None)

    if not isinstance(numeric_level, int):
        raise ValueError(f"Unsupported logging level: {level}")

    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
