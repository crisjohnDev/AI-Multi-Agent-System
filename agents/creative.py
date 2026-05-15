from .base import BaseAgent

class CreativeAgent:
    def run(self, task):
        return f"Creative output for: {task.description}"