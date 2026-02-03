import pandas as pd
import re

def find_age(df, col_name):
    today = pd.Timestamp.today()
    dob = pd.to_datetime(df[col_name], errors="coerce")
    
    df["age"] = today.year - dob.dt.year - (
        (today.month < dob.dt.month) |
        ((today.month == dob.dt.month) & (today.day < dob.dt.day))
    )
    
    return df


def enrolled_days(df, enrollment_date_col):
    today = pd.Timestamp.today()
    
    df["enrolled_days"] = (
        today
        - pd.to_datetime(df[enrollment_date_col], errors="coerce")
    ).dt.days
    
    return df


def flag_in_range(df, value_col, ref_col):
    
    def check_range(row):
        value = row[value_col]
        ref = row[ref_col]
        
        if pd.isna(value) or pd.isna(ref):
            return 0
        
        # Case 1: "<200 mg/dL"
        if "<" in ref:
            upper = float(re.findall(r"\d+\.?\d*", ref)[0])
            return int(value < upper)
        
        # Case 2: "4.0–5.6 %"
        if "–" in ref or "-" in ref:
            nums = re.findall(r"\d+\.?\d*", ref)
            low, high = map(float, nums[:2])
            return int(low <= value <= high)
        
        return 0
    
    df["flag"] = df.apply(check_range, axis=1)
    return df



def encode_col(df, col_name):
    severity_map = {
        "Mild": 0,
        "Moderate": 1,
        "Severe": 2,
        "Critical": 3
    }
    
    df = df.copy()
    df[col_name] = df[col_name].map(severity_map)
    
    return df



      

 