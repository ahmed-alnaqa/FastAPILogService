from typing import List
from app.schemas.log_schema import LogEntry

logs: List[LogEntry] = []

def add_log(log: LogEntry):
    logs.append(log)
    return log

def get_all_logs(skip: int = 0, limit: int = 10):
    # Return paginated slice
    return logs[skip : skip + limit]