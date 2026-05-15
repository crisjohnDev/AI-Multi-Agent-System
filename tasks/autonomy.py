from celery import shared_task
from .models import Task
from core.llm import ask_llm

@shared_task
def generate_autonomous_tasks():

    prompt = """
You are an autonomous system.

Generate 1 useful new task for an AI system.

Return JSON:
{
  "title": "...",
  "description": "..."
}
"""

    response = ask_llm(prompt)

    import json
    try:
        data = json.loads(response)

        Task.objects.create(
            title=data["title"],
            description=data["description"],
            task_type="autonomous"
        )

    except:
        pass