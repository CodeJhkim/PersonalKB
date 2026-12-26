# 프로젝트 지식 수집 Skill

[personalKB MCP](../../mcp/personal-kb/README.md)를 먼저 연결한다. 여러 프로젝트에서 Skill을 쓰려면 personalKB 루트에서 다음 명령으로 사용자 Skill 경로에 연결하고 새 Codex 세션을 연다. 이 명령은 같은 이름의 기존 경로를 덮어쓰지 않는다.

```sh
mkdir -p "$HOME/.agents/skills"
ln -sT "$PWD/tools/skills/capture-knowledge" "$HOME/.agents/skills/capture-knowledge"
```

다른 저장소에서 `$capture-knowledge 지금 구현한 기능과 확인한 테스트를 내 KB에 저장해줘`처럼 요청한다. [Skill 본문](SKILL.md)
