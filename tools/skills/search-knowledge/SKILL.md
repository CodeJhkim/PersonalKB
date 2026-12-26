---
name: search-knowledge
description: Find evidence in the user's personalKB or Obsidian notes and cite the relevant source paths when asked to search their knowledge base.
---

# personalKB 검색

- `pkb-search` MCP의 `query`에 질문에서 뽑은 키워드를 `searches: [{ "type": "lex", "query": "검색어" }]` 형태로 전달하고 `rerank: false`를 지정한다. Pi에서 도구가 바로 보이지 않으면 MCP 어댑터의 도구 조회를 사용한다.
- 결과의 문서 ID와 줄 번호로 `get`을 호출해 본문을 확인한다. 답변에는 근거가 된 노트 경로를 포함한다.
- 결과가 없으면 같은 의미의 키워드로 다시 검색한다. 그래도 찾지 못하면 확인된 근거가 없다고 알린다.
