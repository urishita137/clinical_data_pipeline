import pandas as pd
from src.transformations.clean_data import (
    date_format,
    remove_duplicates,
    remove_missing_values
)
from src.utils.loggers import get_logger
from src.transformations.enrich_data import (
    find_age,
    enrolled_days,
    flag_in_range,
    encode_col
)
from src.transformations.validate_data import validate_and_route,route_df,split_by_flag,check_null_and_split
logger = get_logger("orchestration")

# -------- PATIENTS --------
patients = pd.read_csv("data/staging/ingest_patients.csv")

patients = remove_duplicates(patients)
patients = remove_missing_values(patients)
patients = date_format(patients, "enrollment_date")
patients = date_format(patients, "date_of_birth")

logger.info("Ingest_patients has been cleaned")

# -------- EVENTS --------
events = pd.read_csv("data/staging/ingest_events.csv")

events = remove_duplicates(events)
events = remove_missing_values(events)
events = date_format(events, "event_date")

logger.info("Ingest_events has been cleaned")

# -------- LABS --------
labs = pd.read_csv("data/staging/ingest_labs.csv")

labs = remove_duplicates(labs)
labs = remove_missing_values(labs)
labs = date_format(labs, "test_date")

logger.info("Ingest_labs has been cleaned")

# -------- SITES--------
sites = pd.read_csv("data/staging/ingest_sites.csv")

sites = remove_duplicates(sites)
sites = remove_missing_values(sites)
sites = date_format(sites, "activation_date")

logger.info("Ingest_sites has been cleaned")

patients=find_age(patients,"date_of_birth")
patients=enrolled_days(patients,"enrollment_date")
labs=flag_in_range(labs,"value","reference_range")
events=encode_col(events,"severity")

logger.info("Data has been enriched")

validate_and_route(patients,"data/processed/transformed_patients_df","data/quarantine/quarantined_patients_df")
logger.info("Patients has been transformed and quarantined")

route_df(sites,"data/processed/transformed_sites_df")
logger.info("Sites has been transformed and quarantined")


transformed_events,quarantined_events=check_null_and_split(events, "severity")
route_df(transformed_events,"data/processed/transformed_events_df")
route_df(quarantined_events,"data/quarantine/quarantined_events_df")
logger.info("Events has been transformed and quarantined")

transformed_labs,quarantined_labs=split_by_flag(labs,"flag")
route_df(transformed_labs,"data/processed/transformed_labs_df")
route_df(quarantined_labs,"data/quarantine/quarantined_labs_df")
logger.info("Labs has been transformed and quarantined")




