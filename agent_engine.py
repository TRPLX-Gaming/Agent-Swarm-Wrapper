from swarm_kit import Swarm, Agent
from util_agents.CodeAssistant import code_summarizer

# currently testing and getting used to the tool to later integrate into the backend architecture orchestrated to handle harnessing the agent with full control



swarm = Swarm(agents=[code_summarizer])

result = swarm.execute('CodeSummarizer', 'Inspect only DB and server code (use read_or_list_path with max_chars=4000, recursive=False first). Summarize expected runtime flow and how DB connects/persists in <=8 bullets (~180 words max) so anyone can grasp the project quickly. Skip code dumps and raw errors.')
print(result.final_output)