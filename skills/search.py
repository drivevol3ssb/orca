from .base import Skill

class SearchSkill(Skill):
    def execute(self, query):
        return f"Searching for: {query}"