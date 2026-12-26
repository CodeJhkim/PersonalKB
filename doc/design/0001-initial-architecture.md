# personalKB 개인 지식베이스 초기 아키텍처

- 상태 — 제안
- 작성일 — 2026-12-25
- 관련 문서 — [문서 홈](../README.md) · [ADR 목록](../adr/README.md)

## 1. 목표와 현재 환경

메일, 업무 대화, 문서, 회의록에서 다시 활용할 지식을 추출하고 기존 Obsidian 노트와 연결한다. 사용자가 자연어로 질문하면 관련 노트와 원문 근거를 함께 찾을 수 있어야 한다. 커넥터, 검색 엔진, AI 모델이 바뀌어도 지식은 읽을 수 있는 Markdown으로 남긴다.

초기 확인 시 Windows Vault는 다음 구성이며 `999.KB`는 비어 있었다.

```text
D:\Documents\Obsidian Vault\
├── .obsidian/
├── .smart-env/
├── 1.Project/
├── 2.Area/
├── 3.Resource/
├── 4.Archive/
├── 100.attached file/
└── 999.KB/
```

기존 PARA 영역은 사용자가 관리한다. 초기에는 검색을 위한 읽기만 허용하고 자동 생성 파일은 `999.KB`에만 쓴다. 기존 프로젝트와의 관계는 생성한 노트에서 위키 링크로 표현한다.

## 2. 전체 구조

```mermaid
flowchart TD
    A[메일 · Slack · Drive · 웹 · 기타 API] --> B[Activepieces]
    B --> C[공통 형식 변환 및 검증]
    C --> D[중복 제거와 변경 감지]
    D <--> E[(SQLite 처리 이력)]
    D --> F[AI 지식 추출]
    F --> G[기존 노트 검색과 연결 후보 생성]
    G --> H[999.KB 검토함]
    H -->|승인| I[확정 지식과 출처 노트]
    I --> J[QMD 검색 인덱스]
    K[기존 PARA 노트] --> J
    J --> G
    J --> L[MCP 서버]
    L --> M[Codex 등 AI 클라이언트]
```

원문은 각 서비스에 두고, Vault에는 출처 링크와 필요한 근거 요약을 보관한다. 확정된 지식의 기준은 Markdown이다. 검색 인덱스는 노트에서 재생성하며 수집 위치와 처리 이력은 별도 SQLite 파일에 보관한다. 원문이 삭제되면 링크만으로 원문을 복원할 수 없으므로 원본 보존 범위는 별도로 정한다.

## 3. 오픈소스 활용과 직접 개발할 범위

| 역할 | 우선 검토할 도구 | 활용 방식 |
| --- | --- | --- |
| 수집 및 자동화 | [Activepieces Community Edition](https://github.com/activepieces/activepieces) | 자체 호스팅, 계정 연결, 이벤트 감지, 예약 실행, 웹훅 |
| 검색 | [QMD](https://github.com/tobi/qmd) | Markdown 키워드 및 벡터 검색, 재정렬, MCP 연동 |
| AI 추론 | [Ollama](https://docs.ollama.com/capabilities/structured-outputs) | 로컬 모델과 JSON Schema 기반 추출 |
| 처리 상태 | [SQLite](https://sqlite.org/) | 외부 ID, 변경 감지 값, 처리 상태, 생성 노트 경로 관리 |
| 내부 API | [FastAPI](https://fastapi.tiangolo.com/) 및 [Pydantic](https://docs.pydantic.dev/) | Python으로 수집 이벤트와 AI 출력 검증 |

직접 구현할 부분은 서비스별 데이터를 공통 형식으로 바꾸는 어댑터, 중복 처리, 추출 규칙, 기존 노트와의 연결, 검토 및 Markdown 저장이다. 기존 커넥터가 없는 사내 API도 동일한 입력 계약을 사용한다.

[Onyx](https://github.com/onyx-dot-app/onyx)는 여러 서비스의 통합 검색과 대화가 우선일 때 검토할 대안이다. 이번에는 Obsidian에 편집 가능한 지식을 축적하는 작업을 우선해 수집과 검색을 분리한다. 담당자 변경처럼 시점별 관계를 자주 조회하게 되면 [Graphiti](https://github.com/getzep/graphiti)를 검토한다. 초기 관계 표현에는 위키 링크와 날짜 속성을 사용한다.

QMD와 Activepieces의 설치 방식은 [외부 도구 색인](../../third_party/README.md)에서 관리한다. AI 추론은 [Windows에서 실행 중인 Ollama](../guides/windows-ollama.md)를 사용한다.

## 4. Obsidian 저장 구조

```text
999.KB/
├── 00.Home/          Home.md, Dashboard.md, Recent Changes.md
├── 01.Inbox/         Pending/, Review/
├── 10.Sources/       Email/YYYY/MM/, Slack/, Drive/, Web/, Meeting/, Manual/
├── 20.Knowledge/     Concepts/, HowTo/, Decisions/, Lessons/, References/
├── 30.Entities/      People/, Organizations/, Projects/, Products/, Systems/
├── 40.Maps/          Topics/, Projects/, Timeline/
├── 50.Digests/       Daily/, Weekly/, Monthly/
├── 90.Templates/
└── 99.System/        Schema/, Guidelines/, Index/
```

- **Sources**는 근거가 된 메일, 대화, 문서를 식별한다.
- **Knowledge**는 여러 근거에서 얻은 개념, 결정, 해결 방법을 한 주제씩 정리한다.
- **Entities**는 사람, 조직, 프로젝트, 시스템을 식별한다. 같은 이름의 인물은 별도 확인 후 연결한다.
- **Maps**와 **Digests**는 주제별 탐색과 기간별 회고를 돕는다.

같은 결정을 다룬 메일 30건은 하나의 결정 노트에 여러 출처로 연결할 수 있다. 이후 결정이 번복되면 과거 기록을 남기고 새 결정의 적용 시점과 이전 결정 링크를 추가한다.

## 5. 커넥터 입력 계약

아래는 가상 메일 한 건을 변환한 예시다. 필드와 버전은 구현 전 검토 대상이다.

```json
{
  "schema_version": "1.0",
  "source_type": "email",
  "provider": "gmail",
  "account_id": "personal",
  "external_id": "18fd123456",
  "thread_id": "thread-123",
  "title": "ERP 연동 API 인증 방식 최종 결정",
  "content": "API Key는 관리상의 문제로 제외하고 OAuth 2.0을 적용하기로 결정했습니다.",
  "author": {"name": "김OO", "email": "user@example.com"},
  "created_at": "2026-12-25T09:00:00+09:00",
  "updated_at": "2026-12-25T09:00:00+09:00",
  "url": "https://example.com/mail/18fd123456",
  "attachments": [],
  "metadata": {}
}
```

1. 커넥터는 계정별 수집 범위를 적용하고 공급자의 안정적인 원본 ID를 전달한다. 스레드 ID는 관련 메시지를 묶는 데 사용한다.
2. 처리기는 `provider + account_id + source_type + external_id`로 기존 기록을 찾는다. 내용이 같으면 건너뛰고 달라졌으면 변경 후보를 만든다.
3. 모델은 요약, 결정, 근거, 관련 인물과 프로젝트 후보를 반환한다. 검증에 실패하면 확정 노트에 쓰지 않고 재처리 대상으로 남긴다.
4. 기존 노트와 의미가 비슷하면 병합을 제안한다. 검토가 끝날 때까지 초안은 확정 지식 검색에서 제외한다.
5. 저장 후 처리 이력을 갱신한다. 중간에 실패해도 안정적인 노트 ID로 기존 파일을 찾아 중복 생성을 방지한다.

첫 연결 후보는 [Gmail 라벨](https://www.activepieces.com/pieces/gmail), [Outlook 폴더](https://www.activepieces.com/pieces/microsoft-outlook), [IMAP 폴더](https://www.activepieces.com/pieces/imap)다. 이후 Drive, Slack, Calendar, GitHub, 웹과 RSS, 그룹웨어와 ERP 순으로 필요에 따라 추가한다.

## 6. 추출 결과 예시

앞의 메일에서 생성할 출처 노트와 결정 노트의 예시다. 실제 저장 시 파일명 충돌을 피하도록 ID를 포함한다.

`10.Sources/Email/2026/12/src-email-000123.md`

```markdown
---
id: src-email-000123
type: source
source: email
provider: gmail
source_id: "18fd123456"
date: 2026-12-25
status: processed
tags: [source/email]
---

# ERP 연동 API 인증 방식 최종 결정

[[김OO]]의 메일에 따르면 ERP 연동에 OAuth 2.0을 채택했다.

- [메일 원문](https://example.com/mail/18fd123456)
- [[kb-000045|ERP 연동 인증 방식 결정]]
```

`01.Inbox/Review/kb-000045.md`는 승인 후 `20.Knowledge/Decisions/`로 이동한다.

```markdown
---
id: kb-000045
type: decision
created: 2026-12-25
updated: 2026-12-25
status: pending_review
generated_by: ai
tags: [ERP, API, authentication]
---

# ERP 연동 인증 방식 결정

[[ERP 고도화 프로젝트]]에서 연동 API에 [[OAuth 2.0]]을 채택한다.
[[API Key]] 방식은 관리상의 문제로 제외했다.

## 근거

- [[src-email-000123|ERP 연동 API 인증 방식 최종 결정]]
```

프로젝트명처럼 원문에 명시되지 않은 연결 후보는 검토자가 확인한다.

## 7. 실행 환경과 코드 배치

Windows에서 Obsidian을 실행하고 WSL2에서 수집 및 처리 프로그램을 운영한다. 서비스 배포에는 Docker Compose를 검토한다. WSL에서 접근할 지식 경로는 `/mnt/d/Documents/Obsidian Vault/999.KB`다.

아래는 최초의 단일 앱 구성안이다. 이후 [앱과 도구 설계](0002-apps-and-tools.md)에서 루트 `src/`의 역할을 `apps/`와 `packages/`로 나누고 `tools/`를 추가했다. 현재 디렉터리는 [저장소 구조](../../README.md)를 따른다.

```text
personalKB/
├── doc/
├── compose.yaml
├── .env.example
├── README.md
├── config/             settings.yaml, sources.yaml, rules.yaml
├── workflows/          activepieces/
├── src/                api/, schemas/, extractors/, processors/, storage/, providers/
├── prompts/            classify.md, extract.md, merge.md, summarize.md
├── templates/          노트 생성용 양식
├── tests/
└── data/               state.db, cache/, logs/
```

## 8. 개인정보와 지식 품질

- 초기에 사용자가 지정한 KB 라벨이나 폴더만 읽는다. 광고, 인증번호, 비밀번호, 단순 알림은 제외한다.
- 메일 본문은 신뢰하지 않는 입력으로 다룬다. 본문에 포함된 지시로 도구를 실행하거나 메일을 발송하지 않는다.
- 로컬 추론을 우선한다. 외부 AI 사용은 허용할 데이터와 전송 범위를 정한 후 선택적으로 활성화한다.
- 인증정보는 Vault와 코드 저장소 밖에 둔다. 워크플로 실행 이력과 오류 로그에도 원문이 남는지 확인한다.
- 사람이 편집한 내용은 자동으로 덮어쓰지 않는다. 중요한 결정과 병합은 근거를 확인한 후 승인한다.
- 검색 인덱스와 처리 DB도 개인 데이터로 취급한다. 원문 삭제 시 파생 노트와 인덱스 처리 정책을 정한다.

## 9. 구축 단계와 검증 기준

버전별 기능, 완료 기준, 업데이트 정책은 [구현 마일스톤](../roadmap/README.md)에서 관리한다.

## 10. 미결 사항과 ADR 후보

- Markdown을 장기 지식의 기준으로 삼을 때 원본과 첨부파일을 어디까지 보존할 것인가?
- 첫 메일 공급자와 권한 범위, 과거 메일 수집 기간은 어떻게 정할 것인가?
- 한국어 검색 품질과 로컬 장비 성능을 기준으로 어떤 검색 및 추론 모델을 선택할 것인가?
- 자동 승인 가능한 노트와 사람의 검토가 필요한 변경을 어떻게 구분할 것인가?
- Vault와 처리 DB의 백업 및 복구, 원문 삭제 요청의 전파 방식을 어떻게 정할 것인가?

결정이 내려지면 [ADR 작성 절차](../adr/README.md)에 따라 기록하고 이 문서에서 연결한다.
