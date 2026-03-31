import pandas as pd
from itertools import product
from typing import List

from .types import StrategyConfig, StrategyResult
from .strategy_runner import run_strategy


def generate_configs() -> List[StrategyConfig]:
    entry_range = [-0.01, -0.02, -0.03, -0.04, -0.05]
    tp_range = [0.01, 0.02, 0.03, 0.04]
    sl_range = [0.02, 0.05, 0.10, 0.15]

    return [
        {
            "entry_threshold": entry,
            "tp": tp,
            "sl": sl
        }
        for entry, tp, sl in product(entry_range, tp_range, sl_range)
    ]


def run_scanner(df: pd.DataFrame) -> List[StrategyResult]:
    configs = generate_configs()
    results: List[StrategyResult] = []

    for config in configs:
        metrics = run_strategy(df, config)

        results.append({
            "config": config,
            "metrics": metrics
        })

    return results


def filter_best(results: List[StrategyResult]) -> List[StrategyResult]:
    return [
        r for r in results
        if r["metrics"]["winrate"] > 0.6
        and r["metrics"]["total_return"] > 0
        and r["metrics"]["total_trades"] > 50
    ]