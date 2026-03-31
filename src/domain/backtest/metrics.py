from typing import List, TypedDict

class BacktestMetrics(TypedDict):
    total_trades: float
    winrate: float
    lossrate: float
    total_return: float


def compute_metrics(results: List[float]) -> BacktestMetrics:
    wins = [r for r in results if r > 0]
    losses = [r for r in results if r < 0]

    total = len(results)

    return {
        "total_trades": float(total),
        "winrate": len(wins) / total if total else 0.0,
        "lossrate": len(losses) / total if total else 0.0,
        "total_return": sum(results)
    }