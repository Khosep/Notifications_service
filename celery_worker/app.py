import json
import os

import requests
from celery import Celery
from celery.schedules import crontab

app = Celery('tasks', broker=os.getenv('REDIS_URL'))

app.conf.timezone = 'UTC'

app.conf.beat_schedule = {
    'run-me-every-ten-seconds': {
        'task': 'app.send_weekly_films',
        'schedule': crontab(day_of_week=5),
    }
}


@app.task
def send_weekly_films():
    fake_users = [{"user_id": "1111", "films": ["111", "222", "3333"]},
                  {"user_id": "2222", "films": ["111", "222", "3333"]}]

    requests.post('http://localhost:7555/notif/v1/scheduler/weekly_films',
                  data=json.dumps({"users": fake_users}))
