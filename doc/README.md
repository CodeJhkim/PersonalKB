# personalKB 문서

[초기 아키텍처 설계](design/0001-initial-architecture.md)에서 전체 흐름과 단계별 구축 계획을 확인할 수 있다. 현재는 제안 단계이며 확정된 기술 결정은 없다.

구현 순서와 버전별 완료 기준은 [구현 마일스톤](roadmap/README.md)에 정리했다.

## 문서 지도

| 위치 | 기록할 내용 | 파일명 예시 |
| --- | --- | --- |
| [design](design/) | 시스템 구조, 기능 설계, 데이터 흐름 | `0002-email-ingestion.md` |
| [adr](adr/README.md) | 중요한 기술 결정의 배경, 대안, 결과 | `0001-knowledge-storage.md` |
| [guides](guides/) | 설치, 운영, 장애 대응, 복구 절차 | `restore-vault.md` |
| [reference](reference/) | 구현된 API, 스키마, 설정값 명세 | `source-event.md` |
| [notes](notes/) | 조사, 실험, 회의 기록, 미해결 질문 | `2026-12-25-search-evaluation.md` |
| [templates](templates/) | [설계서 양식](templates/design.md)과 [ADR 양식](templates/adr.md) | 복사해서 사용 |

외부 도구 설치는 [외부 도구 색인](../third_party/README.md), 기존 모델 서비스 연결은 [Windows Ollama 가이드](guides/windows-ollama.md)를 참고한다.

## 설계 문서 목록

| 번호 | 문서 | 상태 | 작성일 |
| --- | --- | --- | --- |
| 0001 | [개인 지식베이스 초기 아키텍처](design/0001-initial-architecture.md) | 제안 | 2026-12-25 |
| 0002 | [앱과 도구 구성 및 프로젝트 지식 수집](design/0002-apps-and-tools.md) | 제안 | 2026-12-25 |
| 0003 | [Windows Outlook 메일 지식 추출](design/0003-outlook-knowledge-ingestion.md) | 제안 | 2026-12-26 |

## 작성 규칙

1. 파일명은 영문 소문자와 하이픈을 사용한다. 설계서와 ADR은 각 폴더에서 독립적으로 네 자리 일련번호를 부여한다.
2. 새 설계서는 위 목록에, ADR은 [결정 기록 목록](adr/README.md)에 등록한다. 나머지 문서는 관련 설계서나 가이드에서 상대 경로로 연결한다.
3. 설계서 상태는 제안, 검토 중, 채택, 대체됨으로 구분한다. 기술 선택이 확정되면 관련 ADR을 양방향으로 연결한다.
4. 프로젝트 문서는 이 디렉터리에, 수집한 개인 지식은 Obsidian의 `999.KB`에 둔다. 실제 메일 본문, 토큰, 인증정보는 문서 예시에 넣지 않는다.
