from fastapi import APIRouter, HTTPException, BackgroundTasks
from api.v1.utils.schemas import TemplateCreate, NotificationCreate, NotificationOut
from services.notification_service import process_event, create_template, send_notification

router = APIRouter()

@router.post("/templates/", response_model=TemplateCreate)
async def create_template_endpoint(template: TemplateCreate):
    try:
        # Сохраняем шаблон в базе данных
        saved_template = await create_template(template)
        return saved_template
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/notifications/", response_model=NotificationOut)
async def create_notification_endpoint(notification: NotificationCreate, background_tasks: BackgroundTasks):
    try:
        # Отправляем задачу на отправку уведомления в фон
        background_tasks.add_task(send_notification, notification)
        return {"id": "job_id_placeholder", "status": "queued"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))