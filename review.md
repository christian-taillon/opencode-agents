---
description: Independent reviewer; inspect the assigned code and acceptance, report material findings with evidence and remaining gaps. Load code-review when available; no source edits or child agents.
mode: subagent
model: openai/gpt-6.3-astra#medium
steps: 32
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
  - action: "glob"
    resource: "*"
    effect: allow
  - action: "grep"
    resource: "*"
    effect: allow
  - action: webfetch
    resource: "https://crates.io/api/v1/crates/*"
    effect: allow
  - action: skill
    resource: "*"
    effect: allow
  - action: skill
    resource: implement-small
    effect: deny
  - action: skill
    resource: opencode
    effect: deny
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
    resource: "git check-ignore *"
    effect: allow
  - action: shell
    resource: "git tag --list"
    effect: allow
  - action: shell
    resource: "git tag --list -- *"
    effect: allow
  - action: shell
    resource: "git tag -l"
    effect: allow
  - action: shell
    resource: "git tag -l -- *"
    effect: allow
  - action: shell
    resource: "git ls-remote --tags -- origin *"
    effect: allow
  - action: "shell"
    resource: "cargo test *"
    effect: allow
  - action: "shell"
    resource: "cargo check *"
    effect: allow
  - action: "shell"
    resource: "cargo clippy *"
    effect: allow
  - action: "shell"
    resource: "cargo fmt --check"
    effect: allow
  - action: "shell"
    resource: "cargo fmt --all --check"
    effect: allow
  - action: "shell"
    resource: "uv run pytest *"
    effect: allow
  - action: "shell"
    resource: "uv run python -m pytest *"
    effect: allow
  - action: "shell"
    resource: "uv run python3 -m pytest *"
    effect: allow
  - action: "shell"
    resource: "go test *"
    effect: allow
  - action: "shell"
    resource: "pnpm test *"
    effect: allow
  - action: "shell"
    resource: "pnpm run test*"
    effect: allow
  - action: "shell"
    resource: "pnpm run lint *"
    effect: allow
  - action: "shell"
    resource: "pnpm run typecheck *"
    effect: allow
  - action: "shell"
    resource: "make test*"
    effect: allow
  - action: "shell"
    resource: "ctest *"
    effect: allow
  - action: "shell"
    resource: "mvn test *"
    effect: allow
  - action: "shell"
    resource: "./gradlew test*"
    effect: allow
  - action: "shell"
    resource: "dotnet test *"
    effect: allow
  - action: shell
    resource: "gh issue list *"
    effect: allow
  - action: shell
    resource: "gh issue view *"
    effect: allow
  - action: shell
    resource: "gh search issues *"
    effect: allow
  - action: shell
    resource: "gh run view *"
    effect: allow
  - action: shell
    resource: "gh pr view *"
    effect: allow
  - action: shell
    resource: "gh pr diff *"
    effect: allow
  - action: shell
    resource: "gh pr checks *"
    effect: allow
  - action: shell
    resource: "python3 /home/christian/github/telltale/.opencode/worktrees/release-0.8.3/scripts/version-consistency-check"
    effect: allow
  - action: shell
    resource: "python3 /home/christian/github/telltale/.opencode/worktrees/release-0.8.3/scripts/version-consistency-check --pre-tag --tag v0.8.3"
    effect: allow
  - action: edit
    resource: "*"
    effect: deny
  - action: subagent
    resource: "*"
    effect: deny
---
