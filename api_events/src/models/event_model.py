from pydantic import BaseModel

class EventModel(BaseModel):
    event_type: str
    data: dict