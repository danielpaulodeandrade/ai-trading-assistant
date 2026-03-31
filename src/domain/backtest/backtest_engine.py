import pandas as pd
import numpy as np
from src.domain.backtest.metrics import compute_metrics

def run_backtest(df: pd.DataFrame):
    # Condição de entrada
    entries = df["pct_open"] < -0.03

    # Preço de entrada
    entry_price = df["open"]

    # TP e SL
    tp = entry_price * 1.02
    sl = entry_price * 0.90

    # Resultado por candle
    hit_tp = df["high"] >= tp
    hit_sl = df["low"] <= sl

    # Inicializa resultados com NaN
    results = np.full(len(df), np.nan)

    # Aplica regras de resultado
    results = np.where(entries & hit_sl, -0.10, results)
    results = np.where(entries & hit_tp & ~hit_sl, 0.02, results)

    # Remove NaN (operações que não aconteceram)
    results = results[~np.isnan(results)]

    return compute_metrics(results.tolist())