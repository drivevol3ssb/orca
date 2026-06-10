from .base import Skill

class MemorySkill(Skill):
    def __init__(self):
        self.memory = {}

    def execute(self, key, value=None):
        if value is not None:
            self.memory[key] = value
            return f"Stored: {key} = {value}"
        return self.memory.get(key, None)