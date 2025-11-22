import logging
from pathlib import Path

from helpers import write_bfile

logger = logging.getLogger(__file__)
handler = logging.StreamHandler()
formatter = logging.Formatter()
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.DEBUG)

def init(repo: Path | str) -> None:
    """Initializes a .git directory.

    Here is the upper level of any git's repo anatomy:

    repository/
    └── .git
        ├── HEAD           # (file) binary index
        ├── objects        # (dir) database of git model objects: blob (ordinary file), commits, trees
        └── refs
            └── heads

    This function creates the following tree.

    Args:
        repo (Path): Directory to initialize as a git repository.
    """

    repo = Path(repo)
    repo.mkdir()
    (repo / ".git").mkdir()
    for name in ["objects", "refs", "refs/heads"]:
        (repo / ".git" / name).mkdir()
    write_bfile(
        (repo / ".git" / "HEAD"),
        b"ref: refs/heads/master"
    )
    logger.info("Successfully initialized empty git repository in %s", repo)

if __name__ == "__main__":
    import shutil
    test_dir = Path("./test_dir").resolve()
    if test_dir.is_dir():
        shutil.rmtree(test_dir)
    init(test_dir)
