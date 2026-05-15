from celery import shared_task
from .models import Task

@shared_task
def system_monitor():

    failed_tasks = Task.objects.filter(status="failed").count()
    pending_tasks = Task.objects.filter(status="pending").count()

    print("FAILED:", failed_tasks)
    print("PENDING:", pending_tasks)

    if failed_tasks > 3:
        print("⚠ System overloaded")