# personalKB CLI

저장소 루트에서 WSL과 Python 3.10 이상으로 실행한다. 기존 Obsidian Vault의 KB 디렉터리를 지정한다.

```sh
export PKB_VAULT='/mnt/d/Documents/Obsidian Vault/999.KB'

tools/cli/pkb/pkb tip --project-id personalkb --key example-tip \
  --title '재사용할 팁' --problem '발생한 문제' \
  --solution '적용한 해결 방법' --source 'README.md 또는 확인한 테스트'

tools/cli/pkb/pkb project --project-id personalkb --title 'personalKB' \
  --purpose '개인 지식 축적' --implemented '로컬 CLI 구현' \
  --stack 'Python, Obsidian' --source 'doc/roadmap/STATUS.md'
```

`--vault`를 하위 명령 앞에 전달해 환경 변수의 경로를 재정의할 수 있다. 명령은 `created` 또는 `existing`과 노트 경로를 출력한다.

초안은 `01.Inbox/Review/`에 생성된다. Obsidian에서 검토한 뒤 `status`를 `approved`로 바꾸고 팁은 `20.Knowledge/HowTo/`, 프로젝트는 `30.Entities/Projects/`로 이동한다. 재시도 시 노트를 계속 찾을 수 있도록 파일명을 유지한다.

프로젝트 ID는 프로젝트마다 하나를 정해 유지한다. 팁의 `--key`는 프로젝트 안에서 고유하게 정한다. 같은 ID로 다시 저장하면 기존 초안이나 위 승인 경로의 파일을 반환한다. 프로젝트 정보 갱신은 v0.1에서 Obsidian 편집으로 처리한다.

## v0.2 KB API 연결

[KB API](../../../apps/kb-api/README.md)를 실행한 뒤 `PKB_API_URL=http://127.0.0.1:8765`를 환경 변수로 설정하거나 하위 명령 앞에 `--api-url http://127.0.0.1:8765`를 전달하면 기존 CLI 명령을 HTTP 경유로 사용할 수 있다. API 모드의 출력 경로는 서버가 관리하는 KB 기준 상대 경로다. API 주소를 설정하지 않은 경우 기존 경로 지정 방식으로 저장한다.
