from agents.registry import AGENTS
from core.workflows import WORKFLOWS
from tasks.models import Memory
from core.memory import get_task_memory

# def execute_workflow(task, workflow_name):

#     steps = WORKFLOWS[workflow_name]

#     result_chain = []
#     current_input = task.description

#     for step in steps:

#         agent = AGENTS[step]

#         task.description = current_input
#         output = agent.run(task)

#         # save memory
#         Memory.objects.create(
#             task=task,
#             key=step,
#             value=output
#         )

#         result_chain.append({
#             "step": step,
#             "output": output
#         })

#         # pass output forward
#         current_input = output

#     return result_chain

def execute_workflow(task, workflow_name, steps):

    result_chain = []
    current_input = task.description

    for step in steps:

        agent = AGENTS[step]

        memory_context = get_task_memory(task)

        task_input = current_input

        if memory_context:
            task_input = f"{current_input}\n\nMEMORY:\n{memory_context}"

        class TempTask:
            def __init__(self, description):
                self.description = description

        output = agent.run(TempTask(task_input))

        Memory.objects.create(
            task=task,
            key=step,
            value=output,
            importance=1.0
        )

        result_chain.append({
            "step": step,
            "output": output
        })

        current_input = output

    return result_chain