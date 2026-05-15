from tasks.models import Memory

def update_importance(task):

    memories = Memory.objects.filter(task=task)

    for m in memories:
        if "error" in m.value.lower():
            m.importance *= 0.5
        else:
            m.importance *= 1.1

        m.save()