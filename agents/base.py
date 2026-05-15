class BaseAgent:
    name = "base"

    def run(self, task):
        raise NotImplementedError("Agent must implement run()")