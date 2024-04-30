from models.event_model import EventModel
from workers.worker import send_notification as celery_send_notification
from db.mongo_storage import save_template

async def process_event(event: EventModel):
    pass

async def create_template(template_data):
    return await save_template(template_data)

async def send_notification(notification_data):
    celery_send_notification.delay(notification_data.dict())
