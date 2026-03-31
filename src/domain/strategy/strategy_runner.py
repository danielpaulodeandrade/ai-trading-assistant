import pandas as pd
import numpy as np
from .types import StrategyConfig
from src.domain.backtest.metrics import compute_metrics

def run_strategy(df: pd.DataFrame, config: StrategyConfig):
    entry = df["pct_open"] < config["entry_threshold"]

    entry_price = df["open"]

    tp = entry_price * (1 + config["tp"])
    sl = entry_price * (1 - config["sl"])

    hit_tp = df["high"] >= tp
    hit_sl = df["low"] <= sl

    results = np.full(len(df), np.nan)

    # SL primeiro (conservador)
    results = np.where(entry & hit_sl, -config["sl"], results)
    results = np.where(entry & hit_tp & ~hit_sl, config["tp"], results)

    results = results[~np.isnan(results)]

    return compute_metrics(results.tolist())