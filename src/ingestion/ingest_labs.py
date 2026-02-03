from pathlib import Path
from src.utils.loggers import get_logger
from src.utils.file_handler import read_excel, write_csv


# ------------------------------------------------------------------
# Logger
# ------------------------------------------------------------------
logger = get_logger("ingest_labs")

# ------------------------------------------------------------------
# Paths
# ------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_PATH = PROJECT_ROOT / "data" / "raw" / "lab_results.xlsx"
STAGING_PATH = PROJECT_ROOT / "data" / "staging" / "ingest_labs.csv"


# ------------------------------------------------------------------
# Ingestion Logic
# ------------------------------------------------------------------
def ingest_labs():
    logger.info("Starting lab ingestion")

    try:
        df = read_excel(RAW_PATH)

        STAGING_PATH.parent.mkdir(exist_ok=True)
        write_csv(df, STAGING_PATH)

        logger.info("Labs ingestion completed successfully")

    except Exception as e:
        logger.exception("Labs ingestion failed")
        raise


# ------------------------------------------------------------------
# Entry Point
# ------------------------------------------------------------------
def main():
    ingest_labs()

main()


