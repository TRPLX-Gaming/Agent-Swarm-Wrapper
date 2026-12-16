from swarm_kit import Agent
from util_tools.files import read_dirs, create_file, append_to_file, read_or_list_path

code_summarizer = Agent(
    name='CodeSummarizer',
    instructions='''
        Inspect files and folders using `read_or_list_path` (always pass `target_path`, e.g. '.' for root).
        Skip `.gitignore` patterns, hidden/build/venv/cache folders, and binaries; keep reads small (`max_chars=3000`, `recursive=False` unless targeted).
        Focus on user-specified files/dirs when given; otherwise inspect key project files only.
        Summarize findings briefly in reasoning—do not paste full file contents.

        Write or update `SUMMARY.md` in the project root with:
        - Tools used
        - Goals & expected outcomes

        Format `SUMMARY.md` entries using timestamp headers: `## [DayOfWeek] dd-mm-yyyy-hh-mm-ss`
        If `SUMMARY.md` exists, append a new timestamped section; if not, create it starting with the first timestamped section.
        Use `append_to_file` (or `create_file`) to write `SUMMARY.md` once at the end.
    '''.strip(),
    tools=[read_dirs, create_file, append_to_file, read_or_list_path],
    model='groq/qwen/qwen3.8-27b' # 'mistral/mistral-small-latest'
)

code_editor = Agent(
    name='CodeEditor',
    instructions='''

    ''',
    tools=[create_file, read_dirs, append_to_file],
    model='groq/qwen/qwen3.8-27b'
)