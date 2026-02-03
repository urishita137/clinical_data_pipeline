from pathlib import Path
from src.utils.loggers import get_logger
from src.utils.file_handler import read_csv, write_csv


# ------------------------------------------------------------------
# Logger
# ------------------------------------------------------------------
logger = get_logger("ingest_sites")

# ------------------------------------------------------------------
# Paths
# ------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_PATH = PROJECT_ROOT / "data" / "raw" / "site_information.csv"
STAGING_PATH = PROJECT_ROOT / "data" / "staging" / "ingest_sites.csv"


# ------------------------------------------------------------------
# Ingestion Logic
# ------------------------------------------------------------------
def ingest_sites():
    logger.info("Starting sites ingestion")

    try:
        df = read_csv(RAW_PATH)

        STAGING_PATH.parent.mkdir(exist_ok=True)
        write_csv(df, STAGING_PATH)

        logger.info("Sites ingestion completed successfully")

    except Exception as e:
        logger.exception("Sites ingestion failed")
        raise


# ------------------------------------------------------------------
# Entry Point
# ------------------------------------------------------------------
def main():
    ingest_sites()

main()


