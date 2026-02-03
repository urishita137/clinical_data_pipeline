import sys
import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()
np.random.seed(42)
random.seed(42)

N = 10000
SITES = [f"SITE_{i}" for i in range(1, 21)]

# -------------------------
# Base clean data
# -------------------------
df = pd.DataFrame({
    "patient_id": range(1, N + 1),
    "site_id": np.random.choice(SITES, N),
    "enrollment_date": [
        fake.date_between(start_date="-2y", end_date="today")
        for _ in range(N)
    ],
    "date_of_birth": [
        fake.date_between(start_date="-75y", end_date="-18y")
        for _ in range(N)
    ],
    "gender": np.random.choice(
        ["Male", "Female", "Other"], N, p=[0.48, 0.48, 0.04]
    ),
    "consent_signed": np.random.choice(
        ["Y", "N"], N, p=[0.95, 0.05]
    ),
    "study_arm": np.random.choice(
        ["Control", "Treatment A", "Treatment B"], N
    )
})

# -------------------------
# 1. Introduce duplicate patient_ids (3–5%)
# -------------------------
dup_count = int(0.04 * N)
dup_indices = np.random.choice(df.index, dup_count, replace=False)
df.loc[dup_indices, "patient_id"] = df.loc[
    np.random.choice(df.index, dup_count), "patient_id"
].values

# -------------------------
# 2. Mixed date formats
# -------------------------
date_indices = np.random.choice(df.index, 800, replace=False)

for i in date_indices[:300]:
    df.at[i, "enrollment_date"] = df.at[i, "enrollment_date"].strftime("%d/%m/%Y")

for i in date_indices[300:600]:
    df.at[i, "enrollment_date"] = df.at[i, "enrollment_date"].strftime("%m-%d-%Y")

for i in date_indices[600:]:
    df.at[i, "enrollment_date"] = df.at[i, "enrollment_date"].strftime("%Y/%m/%d")

# -------------------------
# 3. Missing consent_signed values
# -------------------------
missing_consent_idx = np.random.choice(df.index, 400, replace=False)
df.loc[missing_consent_idx, "consent_signed"] = None

# -------------------------
# 4. Age outliers (outside 18–75)
# -------------------------
outlier_idx = np.random.choice(df.index, 200, replace=False)

# Too young (<18)
for i in outlier_idx[:100]:
    df.at[i, "date_of_birth"] = fake.date_between(start_date="-10y", end_date="-1y")

# Too old (>75)
for i in outlier_idx[100:]:
    df.at[i, "date_of_birth"] = fake.date_between(start_date="-95y", end_date="-80y")

# -------------------------
# Save CSV
# -------------------------
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

df.to_csv(os.path.join(RAW_DIR, "patient_enrollment_data.csv"), index=False)


print("Patient Enrollment dataset created successfully.")

import json
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)

TOTAL_EVENTS = 2000

# Assume valid patient_ids from enrollment table = 1 to 10000
VALID_PATIENT_IDS = list(range(1, 10001))

events = []

for i in range(1, TOTAL_EVENTS + 1):

    # -------------------------
    # Patient ID (some invalid)
    # -------------------------
    if random.random() < 0.08:  # ~8% non-existent patients
        patient_id = random.randint(12000, 15000)
    else:
        patient_id = random.choice(VALID_PATIENT_IDS)

    # -------------------------
    # Event date (some future)
    # -------------------------
    if random.random() < 0.07:
        event_date = fake.date_between(start_date="+1d", end_date="+90d")
    else:
        event_date = fake.date_between(start_date="-1y", end_date="today")

    # Mixed date formats
    date_format = random.choice(
        ["%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y"]
    )
    event_date = event_date.strftime(date_format)

    # -------------------------
    # Severity (missing ~10%)
    # -------------------------
    if random.random() < 0.10:
        severity = None
    else:
        severity = random.choice(
            ["Mild", "Moderate", "Severe", "Critical"]
        )

    event = {
        "event_id": f"AE_{i}",
        "patient_id": patient_id,
        "event_date": event_date,
        "event_type": random.choice(
            ["Headache", "Fever", "Nausea", "Fatigue", "Dizziness"]
        ),
        "severity": severity,
        "description": fake.sentence(),
        "reported_by": random.choice(
            ["Doctor", "Nurse", "Patient", "Caregiver"]
        )
    }

    # -------------------------
    # Varying schema (extra fields)
    # -------------------------
    if random.random() < 0.25:
        event["hospitalization_required"] = random.choice(["Y", "N"])

    if random.random() < 0.15:
        event["resolution_date"] = fake.date_between(
            start_date="-30d", end_date="today"
        ).strftime("%Y-%m-%d")

    events.append(event)

# -------------------------
# Save JSON file
# -------------------------
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # clinical_data_pipeline
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

file_path = os.path.join(RAW_DIR, "adverse_events.json")

with open(file_path, "w") as f:
    json.dump(events, f, indent=2)

print("Adverse Events JSON dataset created successfully.")

import pandas as pd
import numpy as np
import random
from faker import Faker

fake = Faker()
random.seed(42)
np.random.seed(42)

TOTAL_ROWS = 30000
SITES = [f"SITE_{i}" for i in range(1, 21)]
TEST_TYPES = ["HbA1c", "Glucose", "Cholesterol"]

# Reference ranges
REFERENCE_RANGES = {
    "HbA1c": "4.0–5.6 %",
    "Glucose": "70–99 mg/dL",
    "Cholesterol": "<200 mg/dL"
}

# Base dataframe
df = pd.DataFrame({
    "test_id": range(1, TOTAL_ROWS + 1),
    "patient_id": np.random.randint(1, 10001, TOTAL_ROWS),
    "site_id": np.random.choice(SITES, TOTAL_ROWS),
    "test_date": [
        fake.date_between(start_date="-1y", end_date="today")
        for _ in range(TOTAL_ROWS)
    ],
    "test_type": np.random.choice(TEST_TYPES, TOTAL_ROWS)
})

# -------------------------
# Generate values + units
# -------------------------
values = []
units = []
ref_ranges = []

for test in df["test_type"]:
    if test == "HbA1c":
        values.append(round(random.uniform(4.0, 10.0), 2))
        units.append("%")
        ref_ranges.append(REFERENCE_RANGES[test])

    elif test == "Glucose":
        values.append(round(random.uniform(60, 200), 1))
        units.append(random.choice(["mg/dL", "mmol/L"]))
        ref_ranges.append(REFERENCE_RANGES[test])

    else:  # Cholesterol
        values.append(round(random.uniform(120, 320), 1))
        units.append("mg/dL")
        ref_ranges.append(REFERENCE_RANGES[test])

df["value"] = values
df["unit"] = units
df["reference_range"] = ref_ranges

# -------------------------
# 1. Values outside reference range
# -------------------------
outlier_idx = np.random.choice(df.index, 1500, replace=False)
df.loc[outlier_idx, "value"] = df.loc[outlier_idx, "value"] * 1.8

# -------------------------
# 2. Inconsistent units
# -------------------------
unit_idx = np.random.choice(df.index, 2000, replace=False)
df.loc[unit_idx, "unit"] = df.loc[unit_idx, "unit"].apply(
    lambda x: "mmol/L" if x == "mg/dL" else "mg/dL"
)

# -------------------------
# 3. Multiple tests per patient on same date
# -------------------------
duplicate_tests = df.sample(1200)
df = pd.concat([df, duplicate_tests], ignore_index=True)

# -------------------------
# 4. Missing values
# -------------------------
missing_value_idx = np.random.choice(df.index, 800, replace=False)
df.loc[missing_value_idx, "value"] = None

missing_unit_idx = np.random.choice(df.index, 500, replace=False)
df.loc[missing_unit_idx, "unit"] = None

# -------------------------
# Save files
# -------------------------
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # clinical_data_pipeline
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

file_path = os.path.join(RAW_DIR, "lab_results.xlsx")

df.to_excel(file_path, index=False)



print("Lab Results dataset created successfully.")

import pandas as pd
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()
random.seed(42)

TOTAL_SITES = 20
SITE_IDS = [f"SITE_{i}" for i in range(1, TOTAL_SITES + 1)]

records = []

# -------------------------
# Initial site records
# -------------------------
for site_id in SITE_IDS:
    activation_date = fake.date_between(start_date="-3y", end_date="-1y")

    record = {
        "site_id": site_id,
        "site_name": f"{fake.city()} Clinical Center",
        "country": fake.country(),
        "principal_investigator": fake.name(),
        "activation_date": activation_date,
        "status": random.choice(["Active", "Inactive"]),
        "effective_start_date": activation_date,
        "effective_end_date": None,
        "is_current": "Y"
    }
    records.append(record)

df = pd.DataFrame(records)

# -------------------------
# SCD Type 2 changes
# 2–3 sites change PI mid-trial
# -------------------------
scd_sites = random.sample(SITE_IDS, 3)

for site in scd_sites:
    current_row = df[
        (df["site_id"] == site) & (df["is_current"] == "Y")
    ].iloc[0]

    change_date = fake.date_between(
        start_date=current_row["activation_date"] + timedelta(days=120),
        end_date="today"
    )

    # Expire old record
    df.loc[
        (df["site_id"] == site) & (df["is_current"] == "Y"),
        ["effective_end_date", "is_current"]
    ] = [change_date - timedelta(days=1), "N"]

    # Insert new record
    new_record = {
        "site_id": site,
        "site_name": current_row["site_name"],
        "country": current_row["country"],
        "principal_investigator": fake.name(),
        "activation_date": current_row["activation_date"],
        "status": "Active",
        "effective_start_date": change_date,
        "effective_end_date": None,
        "is_current": "Y"
    }

    df = pd.concat([df, pd.DataFrame([new_record])], ignore_index=True)

# -------------------------
# Save CSV
# -------------------------
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # clinical_data_pipeline
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

file_path = os.path.join(RAW_DIR, "site_information.csv")

df.to_csv(file_path, index=False)


print("Site Information (SCD Type 2) dataset created successfully.")

