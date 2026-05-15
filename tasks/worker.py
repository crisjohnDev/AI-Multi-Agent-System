from celery import shared_task
from .models import Task, LongTermMemory

from core.decision_engine import decide_workflow
from core.workflow_executor import execute_workflow

from core.learning import update_importance
from core.planner import generate_plan

@shared_task
def test_task(task_id):

    task = Task.objects.get(id=task_id)
    task.status = "running"
    task.save()

    task.result = "AI Completed"
    task.status = "done"
    task.save()
    update_importance(task)

# @shared_task
# def process_task(task_id):

#     print("🔥 TASK STARTED:", task_id)

#     task = Task.objects.get(id=task_id)
#     task.status = "running"
#     task.save()

#     try:
#         workflow = decide_workflow(task)
#         print("🧠 WORKFLOW:", workflow)

#         result = execute_workflow(task, workflow)

#         print("📦 RESULT:", result)

#         task.result = str(result)
#         task.status = "done"
#         task.save()

#     except Exception as e:
#         print("❌ ERROR:", str(e))

#         task.result = str(e)
#         task.status = "failed"
#         task.save()
#         update_importance(task)

@shared_task
def process_task(task_id):

    print("🔥 TASK STARTED:", task_id)

    task = Task.objects.get(id=task_id)
    task.status = "running"
    task.save()

    try:
        # 🧠 NEW: AI PLANNING BRAIN
        plan = generate_plan(task)

        print("🧠 PLAN:", plan)

        workflow = plan["workflow"]
        steps = plan["steps"]

        # pass steps into executor (IMPORTANT UPGRADE)
        result = execute_workflow(task, workflow, steps)

        task.result = str(result)
        task.status = "done"
        task.save()

        # 🧠 LONG TERM MEMORY STORAGE
        LongTermMemory.objects.create(
            content=str(result),
            source_task_id=task.id,
            importance=1.0
        )

    except Exception as e:
        print("❌ ERROR:", str(e))

        task.result = str(e)
        task.status = "failed"
        task.save()