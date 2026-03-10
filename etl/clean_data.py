import pandas as pd


def clean_companies(df):

    df = df.drop_duplicates(subset=["place_id"])

    df["name"] = df["name"].str.strip()

    df = df.dropna(subset=["name"])

    return df