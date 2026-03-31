import pandas as pd

def compute_features(df: pd.DataFrame) -> pd.DataFrame:
    df["prev_close"] = df["close"].shift(1)

    df["pct_open"] = (df["open"] - df["prev_close"]) / df["prev_close"]
    df["pct_high"] = (df["high"] - df["prev_close"]) / df["prev_close"]
    df["pct_low"]  = (df["low"] - df["prev_close"]) / df["prev_close"]

    return df