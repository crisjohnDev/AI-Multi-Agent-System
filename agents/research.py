from .base import BaseAgent

class ResearchAgent:
    def run(self, task):
        return f"Research result for: {task.description}"