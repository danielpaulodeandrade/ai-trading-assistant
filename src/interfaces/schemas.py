from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    asset: str = Field(default="EURUSD", examples=["EURUSD"])
    timeframe: str = Field(default="M5", examples=["M5"])