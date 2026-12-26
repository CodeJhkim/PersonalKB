"""Write the personalKB QMD collection configuration."""

import json
import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

PARA = {
    "projects": "1.Project",
    "areas": "2.Area",
    "resources": "3.Resource",
    "archive": "4.Archive",
}


def configure(vault: Path, state: Path) -> None:
    vault = vault.resolve(strict=True)
    kb = vault / "999.KB"
    if not kb.is_dir() or kb.resolve() != kb:
        raise ValueError("Expected a 999.KB directory inside the Obsidian Vault")
    collections = {}
    for name, folder in PARA.items():
        path = vault / folder
        if path.is_dir() and path.resolve() == path:
            collections[name] = {"path": str(path), "pattern": "**/*.md"}
    collections["pkb"] = {
        "path": str(kb),
        "pattern": "{20.Knowledge,30.Entities}/**/*.md",
    }
    config_dir = state / "config"
    config_dir.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=config_dir, delete=False
        ) as output:
            temporary_path = Path(output.name)
            json.dump({"collections": collections}, output, ensure_ascii=False, indent=2)
            output.write("\n")
        temporary_path.replace(config_dir / "index.yml")
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        configure(Path(sys.argv[1]), Path(os.environ["PKB_SEARCH_STATE"]))
    except (OSError, ValueError) as error:
        sys.exit(f"pkb-search: {error}")
