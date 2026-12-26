# 외부 도구 관리

| 구성 요소 | 실행 위치 | personalKB와의 연결 | 설치 및 운영 |
| --- | --- | --- | --- |
| QMD | WSL | Markdown 검색, 검색용 MCP | [QMD](qmd/PKB_README.md) |
| Activepieces | WSL의 Docker | 수집 워크플로에서 KB API 호출 | [Activepieces](activepieces/PKB_README.md) |
| Ollama | 기존 Windows 서비스 | KB API에서 HTTP로 모델 호출 | [Windows Ollama](../doc/guides/windows-ollama.md) |

루트 README는 서비스 간 연결과 문서 진입점을 제공한다. 설치와 연동 설정은 각 솔루션의 `PKB_README.md`에서 관리한다. 실행 설정을 추가할 때는 설정 파일을 실행 명령의 기준으로 삼고 문서에서 해당 파일에 연결한다.

```text
third_party/
├── README.md
├── qmd/
│   ├── PKB_README.md
│   └── upstream/         # 소스가 필요한 경우 추가
└── activepieces/
    ├── PKB_README.md
    └── upstream/         # 소스가 필요한 경우 추가
```

- 기본은 공식 패키지 또는 이미지다. 검증 후 버전과 실행 설정을 기록한다.
- 일시적인 소스 확인은 `upstream/`에 로컬로 clone하고 Git 추적에서 제외한다. 공유하거나 다시 빌드해야 하는 소스라면 Git 초기화 후 해당 경로에 submodule을 추가해 커밋을 고정한다. 로컬 clone과 submodule은 같은 경로를 쓰므로 전환 전 로컬 변경을 보존한다. [Git submodule 문서](https://git-scm.com/docs/gitsubmodules)
- personalKB 연동 문서와 설정은 `upstream/` 바깥에 둔다. 업스트림에 패치가 필요하면 포크에 커밋한 뒤 submodule이 해당 커밋을 가리키게 한다.
- Graphiti와 Onyx는 초기 설계의 검토 후보로 유지한다. 설치 대상으로 선정되면 같은 구조로 추가한다.
