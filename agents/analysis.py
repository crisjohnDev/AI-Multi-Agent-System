from .base import BaseAgent

class AnalysisAgent:
    def run(self, task):
        return f"Analysis result for: {task.description}"