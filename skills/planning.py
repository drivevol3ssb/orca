from .base import Skill

class PlanningSkill(Skill):
    def execute(self, task):
        return [
            f"Analyze {task}",
            f"Plan {task}",
            f"Execute {task}"
        ]