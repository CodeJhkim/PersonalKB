# personalKB 진행 현황

- 현재 단계 — v0.3 완료 · v0.4 착수 전
- 완료 마일스톤 — v0.1 로컬 저장, v0.2 프로젝트 지식 저장 연동, v0.3 QMD 검색

## 여기까지 진행

- v0.1에서 CLI로 팁과 프로젝트 초안을 저장했다. Windows Obsidian에서 두 샘플의 제목, 속성, 본문이 정상 표시되는 것을 사용자가 확인했다.
- v0.2에서 WSL 루프백 [KB API](../../apps/kb-api/README.md), [personalKB MCP](../../tools/mcp/personal-kb/README.md), [capture-knowledge Skill](../../tools/skills/capture-knowledge/SKILL.md)을 구현했다. 별도 프로젝트 디렉터리에서 실제 MCP를 호출해 팁과 프로젝트 초안, 재시도, 프로젝트 ID 분리, 리비전 충돌 시 별도 초안, 수동 편집 보존, CLI의 API 경유 저장을 검증했다.
- v0.3에서 [QMD 2.9.0](../../third_party/qmd/PKB_README.md)을 프로젝트 안에 설치하고 `pkb-search` MCP를 WSL Codex에 등록했다. 실제 Vault의 기존 PARA 노트 14개를 색인했고, 한국어 검색 결과에서 예상 노트를 찾아 MCP로 근거를 열었다. 임시 Vault에서 승인된 노트 검색, 본문 수정 후 색인 갱신, 검토함·첨부 제외를 확인했다. 실제 Vault의 KB 승인 폴더는 아직 비어 있다. 기본 검색은 키워드 기반이다.

- WSL과 Windows의 감지된 에이전트에 [공용 Skill과 MCP](../../tools/agents/README.md)를 사용자 범위로 등록했다. WSL 직접 실행과 Windows 브리지 양쪽에서 MCP 검색 및 프로젝트 조회를 검증했다.

## 다음 작업

v0.4의 첫 수집 원천은 Windows Outlook이다. [Outlook 설계](../design/0003-outlook-knowledge-ingestion.md)를 기준으로 일회성 메일 선별과 Windows Ollama 구조화 추출을 먼저 가상 메일로 검증한다. 실제 연동 전 대상 사서함과 시험 폴더 또는 범주를 확인한다.
