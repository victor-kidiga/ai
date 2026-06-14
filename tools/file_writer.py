from pathlib import Path

def write_file(path, content):

    path = Path(path)

    path.write_text(
        content,
        encoding="utf-8"
    )