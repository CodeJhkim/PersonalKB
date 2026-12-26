# 기존 Windows Ollama 연결

personalKB의 KB API는 Windows에서 이미 실행 중인 Ollama와 설치된 모델을 사용한다. 아래 주소는 KB API가 실행될 환경에서 확인한다.

| 실행 환경 | 접속 주소 후보 |
| --- | --- |
| Windows 프로세스 또는 WSL 미러링 모드 | `http://127.0.0.1:11434` |
| WSL 기본 NAT 모드 | `http://<Windows 호스트 IP>:11434`. WSL의 기본 게이트웨이에서 IP를 확인한다. |
| Docker Desktop 컨테이너 | `http://host.docker.internal:11434`. 컨테이너 내부에서 연결을 확인한다. |

호스트 주소를 사용하는 경로는 Ollama가 해당 인터페이스에서 연결을 받을 수 있어야 한다. 먼저 실행 환경에서 연결을 시험하고 필요할 때만 Windows의 Ollama 바인딩과 방화벽 범위를 조정한다. [WSL 네트워크 안내](https://learn.microsoft.com/en-us/windows/wsl/networking) · [Ollama FAQ](https://docs.ollama.com/faq) · [Docker Desktop 네트워크 안내](https://docs.docker.com/desktop/features/networking/networking-how-tos/)

```sh
curl --fail --show-error --max-time 5 http://127.0.0.1:11434/api/tags
```

위 주소를 해당 환경의 주소로 바꾸어 확인한 뒤, API가 반환한 모델 이름을 KB API의 모델 설정에 지정한다. 설정 이름은 구현 시 `PKB_OLLAMA_BASE_URL`과 `PKB_OLLAMA_MODEL`을 사용한다. [Ollama 모델 목록 API](https://docs.ollama.com/api/tags)
