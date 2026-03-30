from typing import Callable, List, TypedDict


class PipelineContext(TypedDict, total=False):
    input: dict[str, str]
    asset: str
    timeframe: str
    analysis: dict[str, str]  


PipelineStep = Callable[[PipelineContext], PipelineContext]


class AnalysisPipeline:

    def __init__(self):
        self.steps: List[PipelineStep] = [
            self.load_input,
            self.mock_analysis
        ]

    def run(self, context: PipelineContext) -> PipelineContext:

        for step in self.steps:
            result = step(context)
            context.update(result)

        return context

    def load_input(self, context: PipelineContext) -> PipelineContext:

        input_data = context.get("input", {})

        asset = input_data.get("asset")
        timeframe = input_data.get("timeframe")

        if asset is None or timeframe is None:
            raise ValueError("Missing required input data")

        return {
            "asset": asset,
            "timeframe": timeframe
        }

    def mock_analysis(self, context: PipelineContext) -> PipelineContext:
        return {
            "analysis": {
                "market_condition": "range",
                "volatility": "low",
                "message": "Initial pipeline working"
            }
        }