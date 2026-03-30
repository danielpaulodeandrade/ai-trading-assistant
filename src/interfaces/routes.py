from fastapi import APIRouter

from src.application.pipeline.analysis_pipeline import AnalysisPipeline
from src.application.builders.context_builder import build_context
from src.interfaces.schemas import AnalyzeRequest

router = APIRouter()


@router.get("/")
def health_check():
    return {"status": "ok"}


@router.post("/analyze")
def analyze(payload: AnalyzeRequest):

    pipeline = AnalysisPipeline()

    context = build_context(payload)

    result = pipeline.run(context)

    return result