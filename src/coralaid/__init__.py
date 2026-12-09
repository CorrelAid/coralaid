import importlib.metadata

from loguru import logger

logger.info(f"coralaid version: {importlib.metadata.version("coralaid")}")
