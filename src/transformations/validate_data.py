import pandas as pd
import os

def validate_and_route(
    df,
    processed_path,
    quarantine_path
):
    
    today = pd.Timestamp.today().normalize()
    df["enrollment_date"] = pd.to_datetime(df["enrollment_date"], errors="coerce")
    
    valid_mask = (
        df["age"].between(18, 75)
        & (df["enrollment_date"] < today)
    )
    
    transformed_patients = df[valid_mask]
    quarantined_patients = df[~valid_mask]
    
    os.makedirs(os.path.dirname(processed_path), exist_ok=True)
    os.makedirs(os.path.dirname(quarantine_path), exist_ok=True)
    
    transformed_patients.to_csv(processed_path, index=False)
    quarantined_patients.to_csv(quarantine_path, index=False)


def route_df(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def check_null_and_split(df, col_name):
    null_mask = df[col_name].isna()
    
    quarantined_df = df[null_mask]
    transformed_df = df[~null_mask]
    
    return transformed_df, quarantined_df

def split_by_flag(df, col_name):
    valid_mask = df[col_name] == 1
    
    transformed_df = df[valid_mask]
    quarantined_df = df[~valid_mask]
    
    return transformed_df, quarantined_df


