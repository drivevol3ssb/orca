from core.agent import Agent
from skills.search import SearchSkill

def test_search_skill():
    agent = Agent()
    agent.register_skill("search", SearchSkill())

    result = agent.use_skill("search", "OpenAI")

    assert result == "Searching for: OpenAI"