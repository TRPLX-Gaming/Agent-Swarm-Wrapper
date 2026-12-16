# will be refactored into a prompt builder module


from pathlib import Path

files_to_check = [
    "main.py",
    "db/database.py"
]

snippets = []

for rel in files_to_check:
    p = Path(rel)
    if p.exists():
        # Keep snippet small (~2,000 chars) to stay well under 6,000 TPM
        text = p.read_text(encoding="utf-8")[:2000]
        snippets.append(f"--- {rel} ---\n{text}")

prompt = (
    "Summarize DB connection and server startup in <=6 short bullets (~120 words max):\n\n"
    + "\n\n".join(snippets)
)