from swarm_kit import Swarm, Agent
from util_tools.files import read_dirs, create_file

# currently testing and getting used to the tool to later integrate into the backend architecture orchestrated to handle harnessing the agent with full control

file_traveler = Agent( 
    name='FileAgent',
    instructions='move up 1 level in the current working directory (./python/agent) and create a .md file containing an arranged list of all the files(excluding the ones in the .venv directory and all __pycache__ folders that appear along the way just show how many files they contain and how frequently they appeared during your file traversal), their paths and the name of their working directory in the outlined directory name. Keep your reasoning compact and summarized to manage tokens',
    tools=[read_dirs, create_file],
    model='groq/qwen/qwen3.8-27b'
)

# hmm

swarm = Swarm(agents=[file_traveler])

result = swarm.execute('FileAgent', 'name the resulting file "la_files"')
print(result.final_output)