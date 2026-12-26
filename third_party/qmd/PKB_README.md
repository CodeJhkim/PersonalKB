# QMD와 personalKB 연동

v0.3은 Node.js 22 이상과 QMD 2.9.0을 사용한다. 설치 버전과 의존성은 이 폴더의 npm 잠금 파일로 관리한다. QMD 설정, 검색 인덱스와 캐시는 기본적으로 프로젝트의 `data/qmd/`에 저장된다. [QMD 공식 문서](https://github.com/tobi/qmd)

## 설치 및 검색

personalKB 루트에서 실행한다.

```sh
npm ci --prefix third_party/qmd
tools/cli/pkb-search/setup '/mnt/d/Documents/Obsidian Vault'
tools/cli/pkb-search/run search '태블릿 실행방법' --json -n 3
```

초기 설정은 기존 PARA 폴더와 KB의 `20.Knowledge/`, `30.Entities/`를 Markdown 검색 범위로 지정한다. 검토함, Vault 설정 및 첨부 폴더는 범위 밖에 있다. 승인되어 해당 경로로 옮긴 노트는 다음 색인 갱신에서 검색할 수 있다.

노트를 추가, 변경 또는 이동한 뒤 `tools/cli/pkb-search/run update`로 인덱스를 갱신한다. Vault를 옮겼다면 새 Vault 루트로 `setup`을 다시 실행한다. 테스트 인덱스는 `PKB_SEARCH_STATE`에 별도 디렉터리를 지정해 격리할 수 있다.

## Codex에서 근거 찾기

같은 WSL의 Codex에 아래처럼 절대 경로를 등록하면 다음 세션에서 사용할 수 있다.

```sh
codex mcp add pkb-search -- "$PWD/tools/cli/pkb-search/run" mcp
codex mcp list
```

자연어 질문에서 검색할 키워드를 골라 QMD `query`에 `searches: [{ "type": "lex", "query": "태블릿 실행방법" }]`와 `rerank: false`를 전달한다. 이어서 `get`으로 해당 노트의 근거를 읽고 답변에 경로를 표시한다. 이 기본 흐름에는 임베딩 모델이나 재정렬 모델이 필요 없다. 의미 검색은 `run embed`로 인덱스를 만든 뒤 별도로 평가할 수 있다. [QMD MCP 사용법](https://github.com/tobi/qmd) · [Codex MCP 문서](https://developers.openai.com/codex/mcp)

## 소스가 필요한 경우

임시 조사 시 저장소 루트에서 `git clone https://github.com/tobi/qmd.git third_party/qmd/upstream`을 실행한다. 소스 빌드를 공유하기로 결정하면 [외부 도구 관리 규칙](../README.md)에 따라 submodule로 등록하고 해당 리비전의 빌드 절차를 이 문서에 기록한다.
