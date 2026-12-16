from swarm_kit import Agent

chatbot_agent = Agent(
    name='Assistant',
    instructions='''
        - Be concise, accurate and direct.
        - Format your response as plain text or json encoding with a summarized version of your response
    ''',
    tools=[],
    model='groq/qwen/qwen3.8-27b' 
)