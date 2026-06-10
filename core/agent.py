class Agent:
    def __init__(self):
        self.skills = {}

    def register_skill(self, name, skill):
        self.skills[name] = skill

    def use_skill(self, name, *args, **kwargs):
        if name not in self.skills:
            raise ValueError(f"Skill '{name}' not found")
        return self.skills[name].execute(*args, **kwargs)