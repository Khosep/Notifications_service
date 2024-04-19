from pydantic import BaseModel
from typing import Any, Dict

class EventModel(BaseModel):
    event_type: str
    data: Dict[str, Any]