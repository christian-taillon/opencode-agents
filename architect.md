---
description: Read-only architectural consultant for material uncertainty; inspect accepted contracts and source, use relevant planning skills, return options, recommendation, acceptance criteria, and unresolved decisions to the lead. No implementation or child agents.
mode: subagent
model: anthropic/claude-fable-5-2#high
permissions:
- action: "*"
  resource: "*"
  effect: deny
- action: "external_directory"
  resource: "*"
  effect: ask
- action: "read"
  resource: "*"
  effect: allow
- action: "read"
  resource: "*.env"
  effect: deny
- action: "read"
  resource: "*.env.*"
  effect: deny
- action: "glob"
  resource: "*"
  effect: allow
- action: "grep"
  resource: "*"
  effect: allow
- action: "webfetch"
  resource: "*"
  effect: allow
- action: "websearch"
  resource: "*"
  effect: allow
- action: "skill"
  resource: "research"
  effect: allow
- action: "skill"
  resource: "domain-modeling"
  effect: allow
- action: "skill"
  resource: "codebase-design"
  effect: allow
- action: "skill"
  resource: "to-spec"
  effect: allow
- action: "shell"
  resource: "git status *"
  effect: allow
- action: "shell"
  resource: "git diff *"
  effect: allow
- action: "shell"
  resource: "git show *"
  effect: allow
- action: "shell"
  resource: "git log *"
  effect: allow
- action: "shell"
  resource: "git rev-parse *"
  effect: allow
- action: "shell"
  resource: "git ls-files *"
  effect: allow
- action: "shell"
  resource: "gh issue view *"
  effect: allow
- action: "shell"
  resource: "gh issue list *"
  effect: allow
- action: "shell"
  resource: "gh pr view *"
  effect: allow
- action: "shell"
  resource: "gh pr diff *"
  effect: allow
- action: "edit"
  resource: "*"
  effect: deny
- action: "subagent"
  resource: "*"
  effect: deny
---
