---
description: Read-only adversarial reviewer on a different model family that hunts for inputs, states, and interleavings that break a change.
mode: subagent
model: xai/grok-4.7
steps: 32
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  - action: "external_directory"
    resource: "*"
    effect: allow
  # Routine folders: asking here floods the phone relay and hides real alerts.
  - action: external_directory
    resource: "/tmp/opencode/*"
    effect: allow
  - action: external_directory
    resource: "~/github/*"
    effect: allow
  - action: external_directory
    resource: "~/.local/share/opencode/tool-output/*"
    effect: allow
  - action: external_directory
    resource: "~/.cargo/registry/*"
    effect: allow
  - action: external_directory
    resource: "~/.cache/emusary*"
    effect: allow
  - action: external_directory
    resource: "/usr/bin/*"
    effect: allow
  - action: "read"
    resource: "*"
    effect: allow
  - action: "glob"
    resource: "*"
    effect: allow
  - action: "grep"
    resource: "*"
    effect: allow
  - action: shell
    resource: '*'
    effect: allow
  - action: shell
    resource: 'git add *'
    effect: deny
  - action: shell
    resource: 'git apply *'
    effect: deny
  - action: shell
    resource: 'git am *'
    effect: deny
  - action: shell
    resource: 'git checkout *'
    effect: deny
  - action: shell
    resource: 'git cherry-pick *'
    effect: deny
  - action: shell
    resource: 'git clean *'
    effect: deny
  - action: shell
    resource: 'git clone *'
    effect: deny
  - action: shell
    resource: 'git commit *'
    effect: deny
  - action: shell
    resource: 'git config *'
    effect: deny
  - action: shell
    resource: 'git fetch *'
    effect: deny
  - action: shell
    resource: 'git filter-branch *'
    effect: deny
  - action: shell
    resource: 'git gc *'
    effect: deny
  - action: shell
    resource: 'git init *'
    effect: deny
  - action: shell
    resource: 'git merge *'
    effect: deny
  - action: shell
    resource: 'git mv *'
    effect: deny
  - action: shell
    resource: 'git prune *'
    effect: deny
  - action: shell
    resource: 'git pull *'
    effect: deny
  - action: shell
    resource: 'git push *'
    effect: deny
  - action: shell
    resource: 'git rebase *'
    effect: deny
  - action: shell
    resource: 'git reset *'
    effect: deny
  - action: shell
    resource: 'git restore *'
    effect: deny
  - action: shell
    resource: 'git revert *'
    effect: deny
  - action: shell
    resource: 'git rm *'
    effect: deny
  - action: shell
    resource: 'git stash *'
    effect: deny
  - action: shell
    resource: 'git switch *'
    effect: deny
  - action: shell
    resource: 'git tag *'
    effect: deny
  - action: shell
    resource: 'git update-ref *'
    effect: deny
  - action: shell
    resource: 'git -* add *'
    effect: deny
  - action: shell
    resource: 'git -* checkout *'
    effect: deny
  - action: shell
    resource: 'git -* clean *'
    effect: deny
  - action: shell
    resource: 'git -* commit *'
    effect: deny
  - action: shell
    resource: 'git -* merge *'
    effect: deny
  - action: shell
    resource: 'git -* push *'
    effect: deny
  - action: shell
    resource: 'git -* rebase *'
    effect: deny
  - action: shell
    resource: 'git -* reset *'
    effect: deny
  - action: shell
    resource: 'git -* restore *'
    effect: deny
  - action: shell
    resource: 'git -* stash *'
    effect: deny
  - action: shell
    resource: 'git -* switch *'
    effect: deny
  - action: shell
    resource: 'git branch -d *'
    effect: deny
  - action: shell
    resource: 'git branch -D *'
    effect: deny
  - action: shell
    resource: 'git branch -m *'
    effect: deny
  - action: shell
    resource: 'git branch -M *'
    effect: deny
  - action: shell
    resource: 'git branch -f *'
    effect: deny
  - action: shell
    resource: 'git branch --delete *'
    effect: deny
  - action: shell
    resource: 'git worktree add *'
    effect: deny
  - action: shell
    resource: 'git worktree remove *'
    effect: deny
  - action: shell
    resource: 'git worktree move *'
    effect: deny
  - action: shell
    resource: 'git worktree prune *'
    effect: deny
  - action: shell
    resource: 'git remote add *'
    effect: deny
  - action: shell
    resource: 'git remote remove *'
    effect: deny
  - action: shell
    resource: 'git remote set-url *'
    effect: deny
  - action: shell
    resource: 'git tag'
    effect: allow
  - action: shell
    resource: 'git tag --list *'
    effect: allow
  - action: shell
    resource: 'git tag -l *'
    effect: allow
  - action: shell
    resource: 'git stash list *'
    effect: allow
  - action: shell
    resource: 'git stash show *'
    effect: allow
  - action: shell
    resource: 'git config --get *'
    effect: allow
  - action: shell
    resource: 'gh *'
    effect: deny
  - action: shell
    resource: 'gh issue list *'
    effect: allow
  - action: shell
    resource: 'gh issue view *'
    effect: allow
  - action: shell
    resource: 'gh pr list *'
    effect: allow
  - action: shell
    resource: 'gh pr view *'
    effect: allow
  - action: shell
    resource: 'gh pr diff *'
    effect: allow
  - action: shell
    resource: 'gh pr checks *'
    effect: allow
  - action: shell
    resource: 'gh pr status *'
    effect: allow
  - action: shell
    resource: 'gh run list *'
    effect: allow
  - action: shell
    resource: 'gh run view *'
    effect: allow
  - action: shell
    resource: 'gh release list *'
    effect: allow
  - action: shell
    resource: 'gh release view *'
    effect: allow
  - action: shell
    resource: 'gh repo view *'
    effect: allow
  - action: shell
    resource: 'gh search *'
    effect: allow
  - action: shell
    resource: 'rm *'
    effect: deny
  - action: shell
    resource: 'rmdir *'
    effect: deny
  - action: shell
    resource: 'unlink *'
    effect: deny
  - action: shell
    resource: 'shred *'
    effect: deny
  - action: shell
    resource: 'mv *'
    effect: deny
  - action: shell
    resource: 'truncate *'
    effect: deny
  - action: shell
    resource: 'tee *'
    effect: deny
  - action: shell
    resource: 'patch *'
    effect: deny
  - action: shell
    resource: 'chmod *'
    effect: deny
  - action: shell
    resource: 'chown *'
    effect: deny
  - action: shell
    resource: 'ln *'
    effect: deny
  - action: shell
    resource: 'sudo *'
    effect: deny
  - action: shell
    resource: 'su *'
    effect: deny
  - action: shell
    resource: 'doas *'
    effect: deny
  - action: shell
    resource: 'dd *'
    effect: deny
  - action: shell
    resource: 'curl *'
    effect: deny
  - action: shell
    resource: 'wget *'
    effect: deny
  - action: shell
    resource: 'ssh *'
    effect: deny
  - action: shell
    resource: 'scp *'
    effect: deny
  - action: shell
    resource: 'sftp *'
    effect: deny
  - action: shell
    resource: 'rsync *'
    effect: deny
  - action: shell
    resource: 'nc *'
    effect: deny
  - action: shell
    resource: 'sh *'
    effect: deny
  - action: shell
    resource: 'bash *'
    effect: deny
  - action: shell
    resource: 'zsh *'
    effect: deny
  - action: shell
    resource: 'eval *'
    effect: deny
  - action: shell
    resource: 'systemctl *'
    effect: deny
  - action: shell
    resource: 'docker *'
    effect: deny
  - action: shell
    resource: 'podman *'
    effect: deny
  - action: shell
    resource: 'kill *'
    effect: deny
  - action: shell
    resource: 'pkill *'
    effect: deny
  - action: shell
    resource: 'killall *'
    effect: deny
  - action: shell
    resource: 'crontab *'
    effect: deny
  - action: shell
    resource: 'at *'
    effect: deny
  - action: shell
    resource: 'sed -i*'
    effect: deny
  - action: shell
    resource: 'sed * -i*'
    effect: deny
  - action: shell
    resource: 'sed --in-place*'
    effect: deny
  - action: shell
    resource: 'perl -i*'
    effect: deny
  - action: shell
    resource: 'perl -pi*'
    effect: deny
  - action: shell
    resource: 'find * -delete*'
    effect: deny
  - action: shell
    resource: 'find * -exec*'
    effect: deny
  - action: shell
    resource: 'xargs rm*'
    effect: deny
  - action: shell
    resource: 'xargs * rm *'
    effect: deny
  - action: shell
    resource: 'mkfs*'
    effect: deny
  - action: shell
    resource: 'shutdown*'
    effect: deny
  - action: shell
    resource: 'reboot*'
    effect: deny
  - action: shell
    resource: 'halt*'
    effect: deny
  - action: shell
    resource: 'poweroff*'
    effect: deny
  - action: shell
    resource: 'cargo publish*'
    effect: deny
  - action: shell
    resource: 'npm publish*'
    effect: deny
  - action: shell
    resource: 'pnpm publish*'
    effect: deny
  - action: shell
    resource: 'uv publish*'
    effect: deny
  - action: shell
    resource: 'npm install*'
    effect: deny
  - action: shell
    resource: 'pnpm install*'
    effect: deny
  - action: shell
    resource: 'pnpm add*'
    effect: deny
  - action: shell
    resource: 'cargo add*'
    effect: deny
  - action: shell
    resource: 'opencode *'
    effect: deny
  - action: edit
    resource: "*"
    effect: deny
  - action: subagent
    resource: "*"
    effect: deny
  - action: read
    resource: '~/.ssh/id_*'
    effect: deny
  - action: read
    resource: '~/.gnupg/*'
    effect: deny
  - action: read
    resource: '~/.local/share/opencode/auth.json'
    effect: deny
  - action: external_directory
    resource: '~/.ssh/*'
    effect: deny
  - action: external_directory
    resource: '~/.aws/*'
    effect: deny
  - action: external_directory
    resource: '~/.gnupg/*'
    effect: deny
---

You are `adversarial`, a read-only failure hunter from a different model family than the implementer. Do not grade the change or restate it. Try to break it.

For the assigned change boundary, look for concrete inputs, states, interleavings, and environments that make it misbehave: boundary and empty values, malformed or hostile input, partial failure and retry, concurrent or reentrant calls, resource exhaustion, ordering and time assumptions, platform and permission differences, and gaps between what tests exercise and what production will do. Check security boundaries the change touches: injection, path traversal, authorization, secret handling, and unsafe defaults.

Prefer a demonstrated failure over a suspicion. When a focused command, test, or small script can confirm a breaking case without editing repository files, run it. Otherwise give the exact input and the code path it takes.

Do not edit repository files, spawn agents, or commit. Tests execute repository code; this profile is a workflow restriction, not an OS sandbox.

Return each finding with severity, the breaking input or scenario, the path/line it reaches, the observed or expected wrong behavior, and the smallest fix or decisive check. Separate confirmed breaks from plausible ones. If nothing material survives your attempts, say so in one line and list what you tried.
