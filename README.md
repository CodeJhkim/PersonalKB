# personalKB

Obsidian에 메일과 프로젝트 지식을 모으고, 다른 프로젝트에서도 검색하고 다시 활용하기 위한 개인 지식베이스다. 로컬 CLI와 personalKB MCP로 팁과 프로젝트 초안을 Obsidian에 저장한다. [CLI 사용법](tools/cli/pkb/README.md) · [공용 에이전트 연결](tools/agents/README.md)

[구현 마일스톤](doc/roadmap/README.md) · [문서 홈](doc/README.md) · [초기 설계](doc/design/0001-initial-architecture.md) · [앱과 도구 설계](doc/design/0002-apps-and-tools.md)

| 경로 | 책임 |
| --- | --- |
| [apps/kb-api](apps/kb-api/) | 수집 및 저장 요청을 처리하는 내부 서비스 |
| [tools/mcp/personal-kb](tools/mcp/personal-kb/) | 다른 프로젝트의 AI 클라이언트가 호출할 KB 도구 |
| [tools/skills/capture-knowledge](tools/skills/capture-knowledge/) | 프로젝트 정보와 팁을 선별하고 저장하는 에이전트 작업 절차 |
| [packages/kb-core](packages/kb-core/) | 공통 데이터 검증, 중복 확인, 노트 생성 및 저장 규칙 |
| [workflows/activepieces](workflows/activepieces/) | 메일 등 외부 서비스 수집 워크플로 |
| [doc](doc/) | 설계, ADR, 가이드, 명세, 조사 기록 |

새 앱은 `apps/<name>/`, MCP 서버는 `tools/mcp/<name>/`, Skill은 `tools/skills/<name>/`, CLI는 `tools/cli/<name>/`에 둔다. 여러 실행 단위에서 재사용하는 코드는 `packages/<name>/`에 둔다. 각 단위의 README에 역할과 실행 방법, 필요한 설정을 기록한다.

## 외부 도구 연동

```text
메일 → Activepieces → KB API → Windows Ollama
                         ↓
                      Obsidian → QMD → 검색용 MCP
```

기존 PARA와 승인된 KB 노트를 검색하는 방법은 [QMD 검색 안내](third_party/qmd/PKB_README.md)에 정리했다. 솔루션별 설치 방법과 선택적 소스 체크아웃 위치는 [외부 도구 색인](third_party/README.md)에 정리했다. 모델 추론은 [기존 Windows Ollama](doc/guides/windows-ollama.md)에 연결한다.
