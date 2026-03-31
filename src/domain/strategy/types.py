from typing import TypedDict
from src.domain.backtest.metrics import BacktestMetrics


class StrategyConfig(TypedDict):
    entry_threshold: float
    tp: float
    sl: float


class StrategyResult(TypedDict):
    config: StrategyConfig
    metrics: BacktestMetrics