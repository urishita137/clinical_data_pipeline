from pathlib import Path
from src.utils.loggers import get_logger
from src.utils.file_handler import read_csv, write_csv
print("Ingest patients script started")


# ------------------------------------------------------------------
# Logger
# ------------------------------------------------------------------
logger = get_logger("ingest_patients")

# ------------------------------------------------------------------
# Paths
# ------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_PATH = PROJECT_ROOT / "data" / "raw" / "patient_enrollment_data.csv"
STAGING_PATH = PROJECT_ROOT / "data" / "staging" / "ingest_patients.csv"
print("RAW PATH:", RAW_PATH)
print("STAGING PATH:", STAGING_PATH)
print("RAW EXISTS:", RAW_PATH.exists())


# ------------------------------------------------------------------
# Ingestion Logic
# ------------------------------------------------------------------
def ingest_patients():
    logger.info("Starting patient ingestion")

    try:
        df = read_csv(RAW_PATH)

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
    ingest_patients()

main()

