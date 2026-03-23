import pandas as pd

def load_data(path):
    df = pd.read_csv(path)

    df["dt"] = pd.to_datetime(df["dt"])
    df["year"] = df["dt"].dt.year

    df = df.dropna()

    return df