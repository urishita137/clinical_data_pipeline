import pandas as pd

def date_format(df, date_col_name):
    
    # convert column to datetime and format
    df[date_col_name] = pd.to_datetime(df[date_col_name], errors="coerce").dt.strftime("%Y-%m-%d")
    
    return df


def remove_duplicates(df):
    df = df.drop_duplicates()
    return df

def remove_missing_values(df):
    df = df.dropna()
    return df



