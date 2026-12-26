"""Loopback-only HTTP interface for personalKB."""

import argparse
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
from urllib.parse import unquote

from kb_core import APPROVED, REVIEW, note_id, save_draft, validate_id


def project_state(root: Path, project_id: str) -> dict:
    validate_id("project_id", project_id)
    notes = []
    for directory in (APPROVED["project"], REVIEW):
        folder = root / directory
        if not folder.resolve().is_relative_to(root):
            raise ValueError("project directory escapes the KB root")
        for path in sorted(folder.glob("project-*.md")):
            if not path.is_file() or not path.resolve().is_relative_to(root):
                continue
            text = path.read_text(encoding="utf-8-sig")
            frontmatter = text.split("\n---\n", 1)[0].splitlines()
            if not frontmatter or frontmatter[0] != "---":
                continue
            expected = {f"project_id: {project_id}", f'project_id: "{project_id}"', f"project_id: '{project_id}'"}
            if any(line.rstrip() in expected for line in frontmatter):
                notes.append({
                    "note_id": path.stem,
                    "path": path.relative_to(root).as_posix(),
                    "revision": sha256(text.encode()).hexdigest(),
                })
    revision = sha256(json.dumps(notes).encode()).hexdigest() if notes else None
    return {"project_id": project_id, "revision": revision, "notes": notes}


def write_note(root: Path, route: str, data: dict) -> dict:
    def field(name: str) -> str:
        value = data.get(name)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be a nonempty string")
        return value

    project_id, title, source = (field(name) for name in ("project_id", "title", "source"))
    validate_id("project_id", project_id)
    conflict = False
    if route == "/v1/tips":
        kind, key = "tip", field("key")
        sections = {"문제": field("problem"), "해결 방법": field("solution")}
        if data.get("conditions") is not None:
            sections["적용 조건"] = field("conditions")
    else:
        kind = "project"
        sections = {"목적": field("purpose"), "구현 현황": field("implemented")}
        if data.get("stack") is not None:
            sections["기술 스택"] = field("stack")
        key = project_id
        if route == "/v1/projects":
            request_id = field("request_id")
            validate_id("request_id", request_id)
            key = sha256(f"project-update:{request_id}".encode()).hexdigest()
            revision = data.get("base_revision")
            if revision is not None and not isinstance(revision, str):
                raise ValueError("base_revision must be a string or null")
            state = project_state(root, project_id)
            identifier = note_id(kind, project_id, key)
            for existing in state["notes"]:
                if existing["note_id"] == identifier:
                    return {"note_id": identifier, "path": existing["path"], "status": "existing"}
            conflict = revision != state["revision"]
            if conflict:
                sections["검토 사항"] = "기준 리비전 이후 프로젝트 노트가 변경되었습니다. 기존 노트와 비교하세요."

    sections["근거"] = source
    path, created = save_draft(root, kind, key, title, project_id, sections)
    status = "created_conflict" if created and conflict else "created" if created else "existing"
    return {"note_id": path.stem, "path": path.relative_to(root).as_posix(), "status": status}


class Handler(BaseHTTPRequestHandler):
    def respond(self, status: int, data: dict) -> None:
        payload = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self) -> None:
        if self.path == "/health":
            self.respond(200, {"status": "ok", "service": "personalkb", "vault": str(self.server.vault)})
        elif self.path.startswith("/v1/projects/"):
            try:
                result = project_state(self.server.vault, unquote(self.path.removeprefix("/v1/projects/")))
            except ValueError as error:
                self.respond(400, {"error": str(error)})
            except OSError:
                self.respond(500, {"error": "Could not read the Vault"})
            else:
                self.respond(200, result)
        else:
            self.respond(404, {"error": "Unknown route"})

    def do_POST(self) -> None:
        if self.path not in {"/v1/tips", "/v1/projects", "/v1/project-drafts"}:
            self.respond(404, {"error": "Unknown route"})
            return
        try:
            if self.headers.get_content_type() != "application/json":
                raise ValueError("Content-Type must be application/json")
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 65536:
                raise ValueError("Request body must be between 1 and 65536 bytes")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Request body must be an object")
            result = write_note(self.server.vault, self.path, data)
        except ValueError as error:
            self.respond(400, {"error": str(error)})
        except OSError:
            self.respond(500, {"error": "Could not write the Vault"})
        else:
            self.respond(200 if result["status"] == "existing" else 201, result)

    def setup(self) -> None:
        self.request.settimeout(5)
        super().setup()

    def log_message(self, format: str, *args) -> None:
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=os.getenv("PKB_VAULT"))
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not args.vault or not args.vault.is_dir():
        parser.error("set --vault or PKB_VAULT to the existing KB directory")
    with HTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.vault = args.vault.resolve()
        print(f"personalKB API on http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
