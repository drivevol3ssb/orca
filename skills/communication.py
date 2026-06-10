from .base import Skill

class CommunicationSkill(Skill):
    def execute(self, message):
        return f"Communicating: {message}"