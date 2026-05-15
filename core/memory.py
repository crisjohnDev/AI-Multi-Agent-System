from tasks.models import Memory

def get_task_memory(task):

    memories = Memory.objects.filter(task=task)

    return "\n".join([
        f"{m.key}: {m.value}" for m in memories
    ])

def get_relevant_memory(task, limit=5):

    memories = Memory.objects.filter(task=task).order_by("-created_at")[:limit]

    return "\n".join([
        f"{m.key}: {m.value}" for m in memories
    ])