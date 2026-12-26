# Activepieces와 personalKB 연동

Activepieces는 메일 폴더나 라벨을 감시하고 수집한 이벤트를 KB API에 전달한다. 프로젝트별 워크플로와 계정 연결 안내는 [워크플로 디렉터리](../../workflows/activepieces/README.md)에 둔다.

## 설치와 연결

1. WSL에서 Docker Compose를 준비한다. 첫 배포 시 공식 Compose 예제와 환경 변수 목록을 확인하고, 사용할 이미지 태그와 필요한 서비스 구성을 personalKB의 배포 설정에 기록한다. [Activepieces 자체 호스팅 안내](https://www.activepieces.com/docs/install/options/docker-compose)
2. Activepieces와 KB API를 같은 Compose 네트워크에서 실행하는 경우 워크플로에서 `http://kb-api:<port>`를 사용한다. `<port>`와 수집 경로는 KB API 구현 시 정한다.
3. 선택한 메일 라벨이나 폴더에서 시험 메시지 한 건을 읽어 KB API의 공통 입력으로 변환한다. 같은 메시지를 다시 전달해 중복 노트가 생기지 않는지 확인한다.
4. 실행 환경별 토큰과 계정 설정은 로컬에서 주입한다. 버전 관리하는 워크플로에는 인증정보나 실제 메일을 포함하지 않는다.

업스트림 코드 수정이나 소스 빌드가 필요하면 `third_party/activepieces/upstream/`에 체크아웃하고 해당 커밋과 빌드 방식을 이 문서에 기록한다. [외부 도구 관리 규칙](../README.md)
