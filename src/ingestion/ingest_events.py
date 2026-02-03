from pathlib import Path
from src.utils.loggers import get_logger
from src.utils.file_handler import read_json, write_csv


# ------------------------------------------------------------------
# Logger
# ------------------------------------------------------------------
logger = get_logger("ingest_events")

# ------------------------------------------------------------------
# Paths
# ------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_PATH = PROJECT_ROOT / "data" / "raw" / "adverse_events.json"
STAGING_PATH = PROJECT_ROOT / "data" / "staging" / "ingest_events.csv"


# ------------------------------------------------------------------
# Ingestion Logic
# ------------------------------------------------------------------
def ingest_events():
    logger.info("Starting patient ingestion")

    try:
        df = read_json(RAW_PATH)

        STAGING_PATH.parent.mkdir(exist_ok=True)
        write_csv(df, STAGING_PATH)

        logger.info("Patients ingestion completed successfully")

    except Exception as e:
        logger.exception("Patients ingestion failed")
        raise


# ------------------------------------------------------------------
# Entry Point
# ------------------------------------------------------------------
def main():
    ingest_events()

main()

