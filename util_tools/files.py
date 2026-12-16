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


def append_to_file(filepath: str, content: str, newline: bool = True) -> str:
    """Append text content to an existing file, or create the file if it does not exist.

    Args:
        filepath: Relative or full path of the target file (e.g., 'logs/notes.md').
        content: The text content to append to the file.
        newline: Prepends a newline before appending when the file is non-empty. Defaults to True.
    """
    try:
        tgt_path = Path(filepath.strip()).resolve()

        # Prevent trying to treat an existing folder as a file
        if tgt_path.is_dir():
            return f"Error: '{tgt_path}' is an existing directory, not a file."

        # Automatically create any missing parent directories
        tgt_path.parent.mkdir(parents=True, exist_ok=True)

        text_to_write = content
        if newline and tgt_path.exists() and tgt_path.stat().st_size > 0:
            existing_text = tgt_path.read_text(encoding="utf-8")
            if not existing_text.endswith("\n") and not content.startswith("\n"):
                text_to_write = f"\n{content}"

        # Open in append mode ('a') so existing files are created if missing or appended if present
        with tgt_path.open("a", encoding="utf-8") as f:
            f.write(text_to_write)

        action = "Appended to" if tgt_path.exists() else "Created"
        return f"Success: {action} file '{tgt_path}' (+{len(text_to_write)} characters)."

    except PermissionError:
        return f"Error: Permission denied when trying to write to '{filepath}'."
    except OSError as e:
        return f"Error: OS error appending to file '{filepath}': {e}"

# print(append_to_file('./summary.md','mhmm'))

def read_or_list_path(
    target_path: str = '.',
    recursive: bool = False,
    max_entries: int = 200,
    max_chars: int = 20000,
) -> str:
    """Read a file's UTF-8 text content or list entries in a directory without modifying anything.

    Args:
        target_path: Relative or full path of a file or directory to inspect (e.g., 'src' or 'notes/todo.md').
        recursive: When target_path is a directory, traverse subdirectories if True. Defaults to False.
        max_entries: Maximum number of directory entries to return when listing a folder. Defaults to 200.
        max_chars: Maximum number of characters to return when reading a file. Defaults to 20000.
    """
    try:
        resolved = Path(target_path.strip()).resolve()

        if not resolved.exists():
            return f"Error: Path '{resolved}' does not exist."

        if resolved.is_dir():
            iterator = resolved.rglob("*") if recursive else resolved.iterdir()
            entries: list[str] = []
            truncated = False

            for item in sorted(iterator, key=lambda p: str(p).lower()):
                if len(entries) >= max_entries:
                    truncated = True
                    break
                rel = item.relative_to(resolved)
                kind = "DIR " if item.is_dir() else "FILE"
                entries.append(f"[{kind}] {rel}")

            if not entries:
                return f"Directory '{resolved}' is empty."

            summary = f"Directory listing for '{resolved}' ({len(entries)} shown):\n" + "\n".join(entries)
            if truncated:
                summary += f"\n... (truncated at {max_entries} entries; narrow target_path or set recursive=False)"
            return summary

        # Open strictly in read-only mode ('r') with UTF-8 encoding
        with resolved.open("r", encoding="utf-8") as f:
            content = f.read(max_chars + 1)

        if len(content) > max_chars:
            clipped = content[:max_chars]
            return (
                f"File '{resolved}' (truncated at {max_chars} characters):\n"
                f"{clipped}\n... [output truncated]"
            )

        return f"File '{resolved}' ({len(content)} characters):\n{content}"

    except UnicodeDecodeError:
        return f"Error: '{target_path}' appears to be a binary or non-UTF-8 file and cannot be displayed as text."
    except PermissionError:
        return f"Error: Permission denied when accessing '{target_path}'."
    except OSError as e:
        return f"Error: OS error reading '{target_path}': {e}"