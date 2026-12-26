"""Markdown draft storage for personalKB."""

import json
import os
import re
import uuid
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile

REVIEW = Path("01.Inbox/Review")
APPROVED = {
    "tip": Path("20.Knowledge/HowTo"),
    "project": Path("30.Entities/Projects"),
}


def validate_id(field: str, value: str) -> None:
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,79}", value):
        raise ValueError(f"{field} must be a lowercase ID of up to 80 characters")


def note_id(kind: str, project_id: str, key: str) -> str:
    identity = json.dumps([kind, project_id, key])
    return f"{kind}-{uuid.uuid5(uuid.NAMESPACE_URL, 'personalKB:' + identity)}"


def save_draft(
    root: Path,
    kind: str,
    key: str,
    title: str,
    project_id: str,
    sections: dict[str, str],
) -> tuple[Path, bool]:
    """Return the note path and whether this call created it."""
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("KB root must be an existing directory")
    for field, value in {"key": key, "project_id": project_id}.items():
        validate_id(field, value)
    if not title.strip() or any(char in title for char in "\r\n"):
        raise ValueError("title must be a nonempty single line")
    if any(not value.strip() for value in sections.values()):
        raise ValueError("note sections must not be empty")

    identifier = note_id(kind, project_id, key)
    target = root / REVIEW / f"{identifier}.md"
    approved = root / APPROVED[kind] / target.name
    for candidate in (approved, target):
        if not candidate.resolve().is_relative_to(root):
            raise ValueError("note path escapes the KB root")
        if candidate.is_file():
            return candidate, False

    attributes = {
        "id": identifier,
        "type": kind,
        "project_id": project_id,
        "title": title,
        "status": "pending_review",
        "created": date.today().isoformat(),
        "schema_version": 1,
    }
    metadata = "\n".join(
        f"{name}: {json.dumps(value, ensure_ascii=False)}"
        for name, value in attributes.items()
    )
    body = "\n\n".join(f"## {name}\n\n{value.strip()}" for name, value in sections.items())
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=target.parent, delete=False
        ) as draft:
            temporary_path = Path(draft.name)
            draft.write(f"---\n{metadata}\n---\n\n# {title}\n\n{body}\n")
            draft.flush()
            os.fsync(draft.fileno())
        try:
            os.link(temporary_path, target)
        except FileExistsError:
            if target.is_file():
                return target, False
            raise
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    return target, True
