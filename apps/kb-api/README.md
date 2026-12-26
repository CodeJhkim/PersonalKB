# KB API

WSL의 personalKB 루트에서 기존 Vault 경로를 지정해 실행한다.

```sh
apps/kb-api/run --vault '/mnt/d/Documents/Obsidian Vault/999.KB'
```

기본 주소는 `http://127.0.0.1:8765`다. 포트가 겹치면 `--port`로 바꾸고 CLI와 MCP의 `PKB_API_URL`도 같은 주소로 설정한다. 이 버전은 같은 WSL 인스턴스의 로컬 호출자용이다.

| 경로 | 기능 |
| --- | --- |
| `GET /health` | 연결 확인 |
| `GET /v1/projects/{project_id}` | 프로젝트 노트 경로 및 현재 기준 리비전 조회 |
| `POST /v1/tips` | 프로젝트 ID와 팁 키로 검토 초안 작성 |
| `POST /v1/projects` | 프로젝트 ID와 요청 ID로 구현 현황 초안 작성 |
| `POST /v1/project-drafts` | v0.1 CLI의 최초 프로젝트 초안 작성 방식 지원 |

쓰기에는 JSON을 사용한다. 결과에는 노트 ID, KB 기준 상대 경로와 상태가 들어간다. 같은 팁 키 또는 같은 프로젝트 업데이트 요청 ID를 재시도하면 `existing`을 반환한다. 수정한 내용을 별도 변경안으로 저장하려면 새 요청 ID를 사용한다. MCP에서 넘긴 기준 리비전이 현재 리비전과 다르면 `created_conflict`로 표시된 별도 초안을 작성한다. 기존 노트와의 병합은 Obsidian에서 검토한다.

[MCP 연결](../../tools/mcp/personal-kb/README.md) · [CLI 사용법](../../tools/cli/pkb/README.md)
