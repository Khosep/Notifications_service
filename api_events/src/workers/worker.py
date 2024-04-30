from .celery import app as celery_app


@celery_app.task
def send_notification(notification_id: str):
    pass
