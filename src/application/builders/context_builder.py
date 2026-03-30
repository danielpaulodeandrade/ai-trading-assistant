from src.application.pipeline.analysis_pipeline import PipelineContext
from src.interfaces.schemas import AnalyzeRequest


def build_context(payload: AnalyzeRequest) -> PipelineContext:
    return {
        "input": payload.model_dump()
    }