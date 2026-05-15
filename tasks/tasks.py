# from celery import shared_task
# from .models import Task

# @shared_task
# def test_task(task_id):

#     task = Task.objects.get(id=task_id)

#     task.status = "running"
#     task.save()

#     import time
#     time.sleep(5)

#     task.result = "AI Task Completed"
#     task.status = "done"

#     task.save()

from celery import shared_task
from .models import Task
from core.decision_engine import decide_workflow
from agents.registry import AGENTS

@shared_task
def process_task(task_id):

    task = Task.objects.get(id=task_id)
    task.status = "running"
    task.save()

    try:
        agent_name = decide_workflow(task)
        agent = AGENTS[agent_name]

        result = agent.run(task)

        task.result = result
        task.status = "done"
        task.save()

    except Exception as e:
        task.result = str(e)
        task.status = "failed"
        task.save()