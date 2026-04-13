from fastapi import APIRouter
from app.services.pipeline_service import get_pipeline, get_stages

router = APIRouter(prefix="/api/pipeline", tags=["pipeline"])

@router.get("")
def pipeline():
    return get_pipeline()

@router.get("/stages")
def stages():
    return get_stages()