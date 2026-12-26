# personalKB 공용 에이전트 연결

글로벌 설정은 각 에이전트의 사용자 계정에 적용된다. 프로젝트마다 별도의 KB를 설치할 필요 없이 같은 Windows Obsidian Vault와 WSL의 검색 인덱스를 사용한다.

| 기능 | 이름 |
| --- | --- |
| Markdown 근거 검색 | MCP `pkb-search`, Skill `search-knowledge` |
| 팁·프로젝트 초안 저장 | MCP `personal-kb`, Skill `capture-knowledge` |

WSL에서는 공용 실행 스크립트를 직접 사용한다. Windows에서는 `wsl.exe`가 같은 스크립트의 stdio를 연결한다. 저장 도구를 처음 사용하면 로컬 KB API를 시작하고 이후 연결은 같은 API를 재사용한다. 검색은 자체 인덱스를 사용하며 API 시작과 독립적으로 동작한다. 기본 검색 범위는 기존 PARA와 승인된 KB 폴더다.

## 등록 대상

| 환경 | 해당 환경에서 등록하는 에이전트 |
| --- | --- |
| WSL | Codex, Antigravity, Pi, Claude Code, Gemini CLI, OpenCode, Cursor, GitHub Copilot CLI |
| Windows | Codex, Antigravity, Pi, Claude Code, Cursor, GitHub Copilot CLI |

공용 Skill 원본은 [검색 Skill](../skills/search-knowledge/SKILL.md)과 [저장 Skill](../skills/capture-knowledge/SKILL.md)이다. WSL 사용자 Skill에는 심볼릭 링크를 사용한다. Windows 사용자 Skill 환경에는 같은 파일을 복사하므로 WSL이 꺼져 있어도 호스트 앱에서 발견할 수 있다. 원본 Skill을 변경했거나 새 에이전트를 설치했다면 WSL의 personalKB 루트에서 다음을 실행한다.

```sh
python3 tools/agents/register.py
```

Pi는 양쪽 환경에 `pi-mcp-adapter@7.0.1`을 설치했다. 새 환경에서는 `pi install npm:pi-mcp-adapter@7.0.1`로 준비한다. 첫 세션에서 도구가 직접 노출되기 전에는 Pi의 `/mcp`에서 찾아 사용할 수 있다. [Pi MCP 어댑터 문서](https://github.com/kaikozlov/pi-mcp-adapter)

이미 열린 에이전트는 설정을 다시 불러오거나 새 세션을 시작한다. 호스트에서 개별 도구 승인 프롬프트가 뜨면 그 호스트의 설정에 따라 승인한다. 예를 들어 “내 KB에서 태블릿 실행방법을 찾아줘”로 검색을 시험할 수 있다.

구성 방식은 각 호스트의 공식 설정 위치를 따른다. [Codex](https://developers.openai.com/codex/mcp) · [Antigravity](https://antigravity.google/docs/mcp/) · [Claude Code](https://code.claude.com/docs/en/mcp) · [OpenCode](https://opencode.ai/docs/mcp-servers/) · [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)
