from fastapi import APIRouter, BackgroundTasks, HTTPException
from models.event_model import EventModel
from services.notification_service import process_event

router = APIRouter()

@router.post("/events/", response_model=EventModel)
async def receive_event(event: EventModel, background_tasks: BackgroundTasks):
    try:
        background_tasks.add_task(process_event, event)
        return event
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))