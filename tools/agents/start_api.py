"""Start or reuse the local KB API for a stdio client."""

import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen


def available(url: str, vault: Path) -> bool:
    try:
        with urlopen(f"{url}/health", timeout=0.4) as response:
            health = json.load(response)
    except (URLError, OSError):
        return False
    except ValueError as error:
        raise RuntimeError(f"Unexpected service at {url}") from error
    if health.get("service") != "personalkb" or health.get("vault") != str(vault):
        raise RuntimeError(f"Another service or Vault is configured at {url}")
    return True


def start() -> str:
    root = Path(__file__).resolve().parents[2]
    vault = Path(os.environ.get("PKB_VAULT", "/mnt/d/Documents/Obsidian Vault/999.KB")).resolve()
    if not vault.is_dir():
        raise RuntimeError(f"KB directory not found: {vault}")
    port = int(os.environ.get("PKB_API_PORT", "8765"))
    url = f"http://127.0.0.1:{port}"
    state = root / "data" / "agent-api"
    state.mkdir(parents=True, exist_ok=True)
    with (state / "start.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if available(url, vault):
            return url
        with (state / "server.log").open("ab") as log:
            process = subprocess.Popen(
                [str(root / "apps/kb-api/run"), "--vault", str(vault), "--port", str(port)],
                cwd=root, stdin=subprocess.DEVNULL, stdout=log,
                stderr=subprocess.STDOUT, start_new_session=True,
            )
            for _ in range(40):
                if process.poll() is not None:
                    break
                if available(url, vault):
                    return url
                time.sleep(0.1)
            if process.poll() is None:
                process.terminate()
            raise RuntimeError(f"KB API did not start. See {state / 'server.log'}")


if __name__ == "__main__":
    try:
        print(start())
    except (OSError, RuntimeError, ValueError) as error:
        sys.exit(f"personalKB: {error}")
