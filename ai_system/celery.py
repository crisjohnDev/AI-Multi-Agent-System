import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ai_system.settings")

app = Celery("ai_system")

app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks(lambda: ["tasks"])


app.conf.beat_schedule = {
    "generate-tasks-every-5-min": {
        "task": "tasks.autonomy.generate_autonomous_tasks",
        "schedule": 300.0,
    },
    "monitor-system-every-1-min": {
        "task": "tasks.monitor.system_monitor",
        "schedule": 60.0,
    },
}