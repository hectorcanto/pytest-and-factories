# alembic/hooks.py
import subprocess
from pathlib import Path

def ruff_post_write(revision_path: str, **kwargs) -> None:
    """
    Run ruff on the newly generated Alembic migration.

    :param revision_path: path to the new migration file
    """
    path = Path(revision_path)
    if path.exists():
        print(f"Running ruff on {path}")
        subprocess.run(["ruff", "check", str(path)], check=False)