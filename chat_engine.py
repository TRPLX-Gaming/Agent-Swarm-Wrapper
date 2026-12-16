from swarm_kit import Swarm
from util_agents.Assistant import chatbot_agent

chat_swarm = Swarm(
    agents=[chatbot_agent],
    verbose=False
)
