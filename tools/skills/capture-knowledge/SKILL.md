---
name: capture-knowledge
description: Save explicitly requested development tips, troubleshooting lessons, or verified project implementation snapshots to personalKB through its MCP tools.
---

# 프로젝트 지식 저장

- 사용자가 지정한 작업에서 확인된 구현과 계획을 구분한다. 근거에는 저장소 식별자, 관련 상대 경로, 확인한 테스트나 커밋을 남긴다. 비밀값, 고객 데이터, 원본 코드 전문은 전달하지 않는다.
- 저장소 이동 후에도 유지되는 프로젝트 ID를 사용한다. 폴더명만 같다는 이유로 기존 ID를 재사용하지 않는다. 저장할 프로젝트를 식별할 수 없을 때만 사용자에게 어떤 기존 ID를 사용할지 명확하게 묻는다.
- 구현 현황은 `get_project`로 리비전을 확인한 뒤 `upsert_project`로 초안을 저장한다. 새 프로젝트이면 `base_revision`에 null을 사용한다. 한 작업의 재시도에는 동일한 `request_id`를 사용한다.
- 재사용할 팁은 `save_tip`으로 저장한다. 문제, 해결 방법, 적용 조건과 근거를 적고 같은 팁의 재시도에는 프로젝트 내에서 동일한 `key`를 사용한다.
- 응답 상태와 상대 경로를 사용자에게 알린다. `created_conflict`이면 검토함에 변경안이 만들어졌으며 기존 노트와 비교가 필요하다고 알린다. 연결 실패 시 저장 성공을 보고하거나 Vault에 직접 쓰지 않는다.
