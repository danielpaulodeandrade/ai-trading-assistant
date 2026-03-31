import pandas as pd

def entry_rule(row: pd.Series) -> bool:
    return row["pct_open"] < -0.03