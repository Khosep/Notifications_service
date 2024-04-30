from celery import Celery
from celery.schedules import crontab
from srs.config.config import settings

app = Celery('worker', broker=settings.CELERY_BROKER_URL)
app.conf.timezone = 'UTC'

app.conf.beat_schedule = {
    'check_templates_every_hour': {
        'task': 'api_events.srs.workers.worker.check_templates',
        'schedule': crontab(minute=0),
    },
}
