# personalKB MCP 서버

MCP 서버는 stdio로 Codex에 연결하며 팁과 프로젝트 현황을 KB API로 저장한다. `get_project`, `save_tip`, `upsert_project`를 제공한다.

personalKB 루트에서 의존성을 설치하고 [KB API](../../../apps/kb-api/README.md)를 먼저 실행한다.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/mcp/personal-kb/requirements.txt
```

다른 프로젝트에서도 쓸 수 있도록 같은 WSL의 Codex에 절대 경로로 등록한다. 아래는 personalKB 루트에서 실행하는 명령이다.

```sh
codex mcp add personal-kb --env PKB_API_URL=http://127.0.0.1:8765 -- "$PWD/tools/mcp/personal-kb/run"
codex mcp list
```

등록 후 다른 프로젝트의 Codex 세션에서 “이번에 구현한 기능과 재사용할 팁을 personalKB에 저장해줘”라고 요청할 수 있다. [Codex MCP 문서](https://developers.openai.com/codex/mcp)

저장 시 근거 정리와 프로젝트 ID 관리를 안내하는 Skill은 선택적으로 활성화할 수 있다. [Skill 등록 안내](../../skills/capture-knowledge/README.md)
