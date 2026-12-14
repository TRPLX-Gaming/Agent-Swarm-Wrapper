from pathlib import Path

def read_dirs(dirname: str = ".") -> str:
    """List all files and folders inside a given directory path. Use '.' for the current directory."""
    # Resolve relative paths (like '../agent') into a clean absolute path
    tgt_path = Path(dirname.strip()).resolve()

    if not tgt_path.exists():
        return f"Error: Directory '{tgt_path}' does not exist."
    if not tgt_path.is_dir():
        return f"Error: '{tgt_path}' is a file, not a directory."

    items = [item.name for item in tgt_path.iterdir()]
    if not items:
        return f"Directory '{tgt_path}' is empty."

    return f"Contents of {tgt_path}:\n" + "\n".join(items)


# print(read_dirs(dirname='./../../python/agent'))

def create_file(filepath: str, content: str, overwrite: bool = False) -> str:
    """Create a new text or markdown file with the given content.

    Args:
        filepath: Relative or full path of the file to create (e.g., 'notes/todo.md').
        content: The text content to write into the file.
        overwrite: Set to True to replace an existing file. Defaults to False.
    """
    try:
        tgt_path = Path(filepath.strip()).resolve()

        # Prevent accidental data loss unless the model explicitly sets overwrite=True
        if tgt_path.exists() and not overwrite:
            return (
                f"Error: File '{tgt_path}' already exists. "
                "Ask the user for confirmation or pass overwrite=True to replace it."
            )

        # Prevent trying to write over an existing folder name
        if tgt_path.is_dir():
            return f"Error: '{tgt_path}' is an existing directory, not a file."

        # Automatically create any missing parent directories
        tgt_path.parent.mkdir(parents=True, exist_ok=True)

        # Write using UTF-8 so Windows doesn't crash on emojis or special symbols
        tgt_path.write_text(content, encoding="utf-8")

        return f"Success: Created file at '{tgt_path}' ({len(content)} characters)."

    except PermissionError:
        return f"Error: Permission denied when trying to write to '{filepath}'."
    except OSError as e:
        return f"Error: OS error creating file '{filepath}': {e}"