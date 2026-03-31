from typing import Literal, Any
from pydantic import BaseModel, Field

OperationType = Literal["describe", "head", "value_counts"]


class PlanStep(BaseModel):
    op: OperationType
    column: str | None = None
    n: int | None = None


class AnalyzeRequest(BaseModel):
    dataset_id: str
    question: str = Field(min_length=1, max_length=2000)


class AnalyzeResponse(BaseModel):
    dataset_id: str
    question: str
    plan: list[PlanStep]
    result: dict[str, Any]