from swarm_kit import Agent
from util_tools.files import read_dirs, create_file

file_traveler = Agent( 
    name='FileAgent',
    instructions='move up 1 level in the current working directory (./python/agent) and create a .md file containing an arranged list of all the files(excluding the ones in the .venv directory and all __pycache__ folders that appear along the way just show how many files they contain and how frequently they appeared during your file traversal), their paths and the name of their working directory in the outlined directory name. Keep your reasoning compact and summarized to manage tokens',
    tools=[read_dirs, create_file],
    model='groq/qwen/qwen3.8-27b'
)