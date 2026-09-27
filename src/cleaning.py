import pandas as pd

def clean_attempts(df):
    df = df.copy()

    if not pd.api.types.is_datetime64_any_dtype(df["ts"]):
        dot = df["ts"].str.match(r"^\d{2}\.\d{2}\.\d{4}")
        ts = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
        ts[dot] = pd.to_datetime(df.loc[dot, "ts"], format="%d.%m.%Y %H:%M:%S")
        ts[~dot] = pd.to_datetime(df.loc[~dot, "ts"], format="%Y-%m-%d %H:%M:%S")
        df["ts"] = ts

    df = df.drop_duplicates(subset="attempt_id")
    df.loc[df["time_sec"].isin([-5, 0, 86400, 99999]), "time_sec"] = pd.NA

    return df

def norm_city(x):
    x = x.strip()
    if x.lower()[:3] == "г. ":
        x = x[3:]

    x = x.lower()

    if x == "спб":
        x = "санкт-петербург"

    return x
    
def clean_students(df):
    df = df.copy()
    df["city"] = df["city"].apply(norm_city)

    df["grade"] = df["grade"].astype("Int64")
    df["signup_date"] = pd.to_datetime(df["signup_date"])
    df["churn_date"] = pd.to_datetime(df["churn_date"])
    
    return df

def clean_leads(df):
    df = df.copy()
    df["channel"] = df["channel"].str.strip().str.lower()

    return df

def clean_tickets(df):
    df = df.copy()

    df = df.drop_duplicates(subset = "ticket_id")
    return df
    