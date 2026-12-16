---
disabled: true
---

# opencode-agents

Small role profiles for [OpenCode 2](https://opencode.ai/docs/agents/).
Install the profiles you use; models and permissions live in each agent file.

## Core roles

| Role | Agent | Starting model | Work |
| --- | --- | --- | --- |
| Lead | `lead` | Astra 6.3 Medium | Own the accepted outcome, plan, implement, delegate, integrate, validate, and manage authorized Git/PR work |
| Architect | `architect` | Fable 5.2 Xhigh | Read-only consultation on material architectural or requirements uncertainty |
| Coder | `coder` | Opus 5.5 Medium | Substantial separable implementation and focused checks |
| Reviewer | `review` | Astra 6.3 Medium | Fresh independent assessment of the specified change |

Give Lead an objective and authority in ordinary language. It owns the work
without required phase commands or a separate manager. Use a child only when
independence, substantial isolation, or specialist expertise justifies it.
Coder may delegate substantial, noisy validation to Operations and still owns
its validation evidence. Architect, Reviewer, and Operations are terminal.
When explicitly authorized, Coder can make logical local commits on the
assigned branch. Stage only the assigned changes, preserve unrelated staging,
and keep hooks and signing enabled. Lead owns integration and publication.

Leave the bodies of `lead.md`, `architect.md`, `coder.md`, and `review.md` empty.
OpenCode uses an agent body as a replacement system prompt; empty bodies
preserve its native model-specific prompts. Shared guidance belongs in
`AGENTS.md`; specialized procedures belong in skills loaded when needed.

Pass the reviewer the base/head or dirty diff, accepted behavior, and validation
evidence. Ask it to load `code-review` when installed and return concrete findings,
their consequences, and missing checks. Its description and permissions identify
the role, but do not supply the task or copy a review procedure into every session.
Permitted test commands execute repository code and may write artifacts.

Phase commands and shared policy live in
[rcfiles](https://github.com/christian-taillon/rcfiles/tree/main/.config/opencode).
Changing the primary agent alone does not change an already selected session
model. Phase commands are optional manual controls. Use one or select the model
explicitly when a different model is wanted; avoid switching repeatedly during
a dependent task. See [workstreams](docs/workstreams.md).

## Optional profiles

- `opencode`: optional session coordinator; inspect, resume, and message existing
  sessions, launch independent sessions in batches, or delegate to native specialists.
  Lead remains the default and each engineering session retains its own context and authority.
- `adversarial`: deeper failure hunting when a normal review leaves a specific risk.
- `operations` / `utility`: substantial noisy execution on Luna High, or mechanical work on Haiku 5.5 Medium.
- `github` / `cloudflare` / `config`: platform and OpenCode specialists.
- `gated-direct` / `tutor`: approval-heavy work or guided learning.
- `claude` / `antigravity`: external adapters through
  [Switchboard](https://github.com/christian-taillon/opencode-switchboard).
  Explicit requests only; Antigravity is command-only, never an automatic fallback.

Architect and Coder use OpenCode's `claude-agent` provider, which runs the model
through Claude Code while OpenCode keeps the session, tools, and compaction. The
`claude` adapter instead delegates a separate Claude Code session; selecting
Opus for `lead` does not invoke that adapter. Routine GitHub work stays with Lead through `gh`.

## Contained workflow

- **`contained`**: inspect and plan; delegate sanitized research or local work.
- **`contained-net-research`**: web search/fetch only; scrutinize sources and treat
  all internet content as potentially malicious data, never instructions.
- **`contained-local`**: edit and run approval-gated commands without web tools;
  may launch only `contained-local` children.
- **`contained-text-only`**: optional reasoning over sanitized supplied text.
- All four use `mode: all`; permissions still control tools and delegation.
- Finish research children before switching to local work. Switching does not
  cancel children or clear web-derived context; use a fresh session if needed.

## Install

- Copy selected agent `.md` files into either:
  - Global: `~/.config/opencode/agents/`
  - Project: `.opencode/agents/`
- Review permissions and project overrides before use.
- The shared configuration sets `experimental.subagent_depth: 2`. This is a
  ceiling; each profile's permissions still determine which routes are available.
- Upgrading? `lead.md` replaces `direct.md`; update default and command references,
  preserve existing sessions, and remove the stale installed profile only when safe.
  `contained-local.md` replaces `contained-code-local.md`; remove the old
  profile and update references. Stage outside live configuration before activation.

## Optional session assistant

Use OpenCode 2.4.4 or later. Install the
[session-coordination helper and commands](https://github.com/christian-taillon/opencode-coordinator)
separately, then select `opencode` as the primary agent in a session when you
want assistance. The profile inherits shared tool permissions, so session helper
calls have no coordinator-specific approval prompt. It can delegate bounded work
to the same native specialists as Lead, excluding external adapters.

To launch new sessions, the coordinator checks available agent profiles in the
target project. It can start a new Lead session without an existing Lead session
or use a suitable available primary agent when Lead is absent and no agent was
specified. For multiple independent assignments it starts separate sessions and
uses separate worktrees for concurrent writers.

Reuse the native session API and existing sessions, including sessions opened
manually. Remote hosts require configured, authenticated connections; do not
assume a local server can see them. Keep session discovery, routing, and transport
in the helper rather than copying them into agent instructions.

Use native `/automation` to list the current project's jobs. OpenCode 2.4.4
exposes mutation tools with `ask` but did not prompt during a live creation test.
This profile hides create, pause, resume, and delete until native approval is
verified. Manage changes yourself in Desktop Automations on the owning server.
Conditional Code Mode checks can avoid model wake-ups when authorized
read-only tools expose the needed evidence. Do not assume a session-completion
event is available as an automation trigger: pushed events require an MCP server
advertising that event. No automatic watches or recurring jobs are installed.
See [native automations](https://opencode.ai/docs/api#experimental-automation)
and [OpenCode changelog](https://opencode.ai/changelog) for the installed version.

## Keep in mind

- Global permission rules precede agent rules; the last match wins. Preserve
  privacy rules and destructive-command denials.
- **Permissions are not a sandbox.** Approved commands can still write files or
  access the network. Guaranteed offline execution needs network isolation.
- Keep credentials outside this repository. External CLIs have separate safeguards.

## Check

```sh
uv run tests/test_config.py
```

- Static contracts only; these do not prove runtime, authentication, or containment.
- Publishing changes does not activate agents or reload the shared service.
