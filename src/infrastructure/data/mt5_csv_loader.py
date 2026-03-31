import pandas as pd

def load_mt5_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, sep="\t")

    df.columns = [
        "date", "time", "open", "high", "low", "close",
        "tickvol", "vol", "spread"
    ]

    df["datetime"] = pd.to_datetime(df["date"] + " " + df["time"])

    return df.sort_values("datetime")