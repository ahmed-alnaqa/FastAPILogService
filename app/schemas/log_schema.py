from pydantic import BaseModel
from datetime import datetime

class LogEntry(BaseModel):
    level: str
    message: str
    timestamp: datetime = datetime.now()
