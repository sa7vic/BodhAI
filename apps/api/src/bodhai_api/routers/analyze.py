from fastapi import APIRouter, HTTPException
from bodhai_api.core.errors import DatasetNotFound, InvalidOperation
from bodhai_api.schemas.analyze import AnalyzeRequest, AnalyzeResponse
from bodhai_api.services.dataset_service import load_dataset_df
from bodhai_api.services.planner_service import plan_from_question
from bodhai_api.services.execute_service import execute_plan

router = APIRouter()


@router.post("", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest):
    try:
        df = load_dataset_df(req.dataset_id)
        plan = plan_from_question(df, req.question)
        result = execute_plan(df, plan)
        return AnalyzeResponse(dataset_id=req.dataset_id, question=req.question, plan=plan, result=result)

    except DatasetNotFound as e:
        raise HTTPException(status_code=404, detail=str(e))
    except InvalidOperation as e:
        raise HTTPException(status_code=400, detail=str(e))