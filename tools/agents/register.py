"""Install the shared personalKB integrations for the detected local agents."""

import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[2]
LAUNCHER = str(ROOT / "tools/agents/pkb-mcp")
SERVERS = {"personal-kb": "write", "pkb-search": "search"}
SKILLS = ("capture-knowledge", "search-knowledge")


def windows_shell(arguments: list[str]) -> list[str]:
    quoted = ["'" + argument.replace("'", "''") + "'" for argument in arguments]
    script = "& " + " ".join(quoted) + "; exit $LASTEXITCODE"
    encoded = base64.b64encode(script.encode("utf-16le")).decode("ascii")
    return ["powershell.exe", "-NoProfile", "-EncodedCommand", encoded]


def install_mcp(cli: str, prefix: list[str], home: Path, windows: bool = False) -> None:
    for name, mode in SERVERS.items():
        args = [*prefix, mode]
        if cli == "codex":
            command = ["codex", "mcp", "add", name, "--", *args]
        elif cli == "agy":
            command = ["agy", "mcp", "add", name, *args]
        else:
            config = home / ".claude.json"
            if config.exists():
                spec = json.loads(config.read_text(encoding="utf-8-sig")).get("mcpServers", {}).get(name, {})
                if spec.get("command") == args[0] and spec.get("args") == args[1:]:
                    continue
            command = [cli, "mcp", "add", "--scope", "user", "--transport", "stdio", name, "--", *args]
        subprocess.run(windows_shell(command) if windows else command, check=True, cwd=Path.home())


def merge_json(path: Path, key: str, servers: dict) -> None:
    config = json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else {}
    entries = config.setdefault(key, {})
    if all(entries.get(name) == specification for name, specification in servers.items()):
        return
    entries.update(servers)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as output:
            temporary_path = Path(output.name)
            json.dump(config, output, ensure_ascii=False, indent=2)
            output.write("\n")
        temporary_path.replace(path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def install_skills(destinations: list[Path], windows: bool = False) -> None:
    for folder in destinations:
        folder.mkdir(parents=True, exist_ok=True)
        for name in SKILLS:
            source = ROOT / "tools/skills" / name
            target = folder / name
            if target.is_symlink() and target.resolve() == source:
                continue
            if windows:
                # Native apps can discover these files even when WSL is stopped.
                target.mkdir(exist_ok=True)
                document = target / "SKILL.md"
                marker = target / ".personalkb-source"
                if document.exists() and not marker.exists():
                    raise ValueError(f"Existing Skill requires review: {document}")
                shutil.copyfile(source / "SKILL.md", document)
                marker.touch()
            else:
                target.symlink_to(source, target_is_directory=True)


def entries(prefix: list[str], flavor: str = "stdio") -> dict:
    if flavor == "opencode":
        return {
            name: {"type": "local", "command": [*prefix, mode], "enabled": True}
            for name, mode in SERVERS.items()
        }
    return {
        name: {
            "command": prefix[0],
            "args": [*prefix[1:], mode],
            **({"directTools": True} if flavor == "pi" else {}),
        }
        for name, mode in SERVERS.items()
    }


def main() -> int:
    linux = Path.home()
    win_value = subprocess.check_output(
        ["powershell.exe", "-NoProfile", "-Command", "$env:USERPROFILE"], text=True
    ).strip()
    win = Path(subprocess.check_output(["wslpath", "-u", win_value], text=True).strip())
    distro = os.environ["WSL_DISTRO_NAME"]
    native = ["wsl.exe", "--distribution", distro, "--user", os.environ.get("USER", linux.name), "--exec", LAUNCHER]
    local = [LAUNCHER]
    steps = []
    for name in ("codex", "agy", "claude"):
        if shutil.which(name):
            steps.append((f"WSL {name}", install_mcp, (name, local, linux)))
    windows_agents = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command",
         "Get-Command codex,agy,claude,gemini,copilot -ErrorAction SilentlyContinue | ForEach-Object { $_.Name }; exit 0"],
        capture_output=True, text=True, check=True,
    ).stdout
    for name in sorted({Path(value).stem.lower() for value in windows_agents.splitlines()}):
        if name in {"codex", "agy", "claude"}:
            steps.append((f"Windows {name}", install_mcp, (name, native, win, True)))
    for home, prefix, host in ((linux, local, "WSL"), (win, native, "Windows")):
        if (home / ".pi/agent").is_dir():
            steps.append((f"{host} Pi", merge_json, (home / ".pi/agent/mcp.json", "mcpServers", entries(prefix, "pi"))))
        if (home / ".cursor").is_dir():
            steps.append((f"{host} Cursor", merge_json, (home / ".cursor/mcp.json", "mcpServers", entries(prefix))))
    if shutil.which("gemini"):
        steps.append(("WSL Gemini CLI", merge_json, (
            linux / ".gemini/settings.json", "mcpServers", entries(local)
        )))
    if "gemini" in {Path(value).stem.lower() for value in windows_agents.splitlines()}:
        steps.append(("Windows Gemini CLI", merge_json, (
            win / ".gemini/settings.json", "mcpServers", entries(native)
        )))
    for home, prefix, host, installed in (
        (linux, local, "WSL", bool(shutil.which("copilot"))),
        (win, native, "Windows", "copilot" in {Path(value).stem.lower() for value in windows_agents.splitlines()}),
    ):
        if installed:
            servers = entries(prefix)
            servers["personal-kb"].update(type="local", tools=["get_project", "save_tip", "upsert_project"])
            servers["pkb-search"].update(type="local", tools=["query", "get", "status"])
            steps.append((f"{host} Copilot CLI", merge_json, (home / ".copilot/mcp-config.json", "mcpServers", servers)))
    if shutil.which("opencode"):
        steps.append(("WSL OpenCode", merge_json, (
            linux / ".config/opencode/opencode.jsonc", "mcp", entries(local, "opencode")
        )))
    skill_folders = [
        ".agents/skills", ".pi/agent/skills", ".claude/skills", ".cursor/skills",
        ".gemini/skills", ".gemini/config/skills", ".copilot/skills",
    ]
    steps.extend([
        ("WSL Skills", install_skills, ([linux / path for path in skill_folders],)),
        ("Windows Skills", install_skills, ([win / path for path in skill_folders], True)),
    ])
    failed = False
    for label, action, args in steps:
        try:
            action(*args)
            print(f"Configured {label}", flush=True)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            print(f"{label}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
