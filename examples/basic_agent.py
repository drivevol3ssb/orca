from core.agent import Agent
from skills.search import SearchSkill
from skills.planning import PlanningSkill

agent = Agent()

agent.register_skill("search", SearchSkill())
agent.register_skill("planning", PlanningSkill())

print(agent.use_skill("search", "Python"))
print(agent.use_skill("planning", "Build an AI agent"))