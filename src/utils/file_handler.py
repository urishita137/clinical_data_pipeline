import os
import pandas as pd
from src.utils.loggers import get_logger
logger = get_logger("file_handler")

def ensure_directory(path: str):
    if path:
        os.makedirs(path, exist_ok=True)


# -------- READERS --------

def read_csv(path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(path)
        logger.info(f"Read CSV: {path}")
        return df
    except Exception as e:
        logger.error(f"Failed to read CSV {path}: {e}")
        raise


def read_json(path: str) -> pd.DataFrame:
    try:
        df = pd.read_json(path)
        logger.info(f"Read JSON: {path}")
        return df
    except Exception as e:
        logger.error(f"Failed to read JSON {path}: {e}")
        raise


def read_excel(path: str, sheet_name=0) -> pd.DataFrame:
    try:
        df = pd.read_excel(path, sheet_name=sheet_name)
        logger.info(f"Read Excel: {path}")
        return df
    except Exception as e:
        logger.error(f"Failed to read Excel {path}: {e}")
        raise


# -------- WRITERS --------

def write_csv(df: pd.DataFrame, path: str, index: bool = False):
    try:
        ensure_directory(os.path.dirname(path))
        df.to_csv(path, index=index)
        logger.info(f"Wrote CSV: {path}")
    except Exception as e:
        logger.error(f"Failed to write CSV {path}: {e}")
        raise


def write_json(df: pd.DataFrame, path: str):
    try:
        ensure_directory(os.path.dirname(path))
        df.to_json(path, orient="records", indent=2)
        logger.info(f"Wrote JSON: {path}")
    except Exception as e:
        logger.error(f"Failed to write JSON {path}: {e}")
        raise


def write_excel(df: pd.DataFrame, path: str, index: bool = False):
    try:
        ensure_directory(os.path.dirname(path))
        df.to_excel(path, index=index)
        logger.info(f"Wrote Excel: {path}")
    except Exception as e:
        logger.error(f"Failed to write Excel {path}: {e}")
        raise
