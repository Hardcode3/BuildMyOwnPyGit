from pathlib import Path

def read_bfile(path: Path) -> bytes:
    """Reads a binary file and returns its raw bytes content.

    Args:
        path (Path): Binary file to read.

    Returns:
        bytes: Raw file bytes content.
    """
    with open(path, mode="rb") as f:
        return f.read()

def write_bfile(path: Path, data) -> None:
    """Writes (replaces) file's content with the specified buffer data.

    Args:
        path (Path): Path to file to write the buffer to.
        data (Buffer): Buffer to write to the file.
    """
    with open(path, mode="wb") as f:
        _ = f.write(data)
