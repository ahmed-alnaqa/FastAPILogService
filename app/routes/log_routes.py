from fastapi import APIRouter, Query
from app.schemas.log_schema import LogEntry
from app.models.log_model import add_log, get_all_logs
router = APIRouter()

@router.post("/logs")
def create_log(log: LogEntry):
    return add_log(log)

@router.get("/logs")
def read_logs(skip: int = Query(0, ge=0), limit: int = Query(10, gt=0, le=100)):
    """
    Retrieve logs with pagination.
    - skip: how many logs to skip
    - limit: how many logs to return (max 100)
    """
    return get_all_logs(skip=skip, limit=limit)