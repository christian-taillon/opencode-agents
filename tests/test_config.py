# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6,<7"]
# ///
"""Static V2 contracts; contained profiles checked against V2.4.1 docs/schema.

Other contracts retain their V2.0.26 baseline. Not a runtime or sandbox test.

Default inputs are portable and sanitized. --config opts into inspecting a
supplied JSON installation candidate without credential interpolation/output.
"""

import argparse
import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
PREVIOUS_CLOUDFLARE = "cloudflare" + "-expert"
RETIRED = {
    "direct",
    "code",
    "orchestrator",
    "autopilot",
    "ops-fast",
    "ops-context",
    "qwen-task",
    "yolo",
    "contained-code-local",
    PREVIOUS_CLOUDFLARE,
}
PRIMARIES = {"lead", "contained", "contained-local", "opencode"}
DEFAULT_ALLOW_AGENTS = {"lead", "coder", "operations", "utility"}
ADAPTERS = {"claude", "antigravity"}
LEAVES = {
    "architect",
    "review",
    "adversarial",
    "utility",
    "operations",
    "config",
    "github",
    "cloudflare",
    "gated-direct",
    "tutor",
    *ADAPTERS,
    "contained-net-research",
    "contained-text-only",
}
WORKERS = LEAVES | {"coder"}
FIELDS = {
    "model",
    "request",
    "system",
    "description",
    "mode",
    "hidden",
    "color",
    "steps",
    "disabled",
    "permissions",
}
CONFIG_FIELDS = {
    "$schema",
    "shell",
    "model",
    "default_agent",
    "update",
    "share",
    "enterprise",
    "username",
    "permissions",
    "agents",
    "snapshots",
    "watcher",
    "formatter",
    "lsp",
    "media",
    "tool_output",
    "mcp",
    "compaction",
    "skills",
    "commands",
    "instructions",
    "references",
    "websearch",
    "plugins",
    "worktree",
    "warming",
    "providers",
    "experimental",
}


def read_safe(path):
    if any(p.is_symlink() for p in (path, *path.parents)) or any(
        re.search(r"(?:^|\.)env(?:\.|$)", p) for p in path.parts
    ):
        raise ValueError("Refusing sensitive or symlink input")
    return path.read_text(encoding="utf-8")


def load_agents(root):
    agents, bodies = {}, {}
    for path in sorted(root.rglob("*.md")):
        text = read_safe(path)
        front = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
        if not front:
            raise ValueError("Missing agent/document frontmatter")
        data = yaml.safe_load(front[1])
        if not isinstance(data, dict):
            raise ValueError("Invalid frontmatter object")
        if data.get("disabled"):
            continue
        name = path.relative_to(root).with_suffix("").as_posix()
        agents[name], bodies[name] = data, text[front.end() :]
    return agents, bodies


def has_rule(data, action, resource, effect):
    return {"action": action, "resource": resource, "effect": effect} in data.get(
        "permissions", []
    )


def matches(value, pattern):
    expression = (
        re.escape(pattern.replace("\\", "/"))
        .replace(r"\ ", " ")
        .replace(r"\*", ".*")
        .replace(r"\?", ".")
    )
    if expression.endswith(" .*"):
        expression = expression[:-3] + "( .*)?"
    return re.fullmatch(expression, value.replace("\\", "/"), re.S) is not None


def effect(action, resource, *rulesets):
    result = "ask"
    for rules in rulesets:
        for rule in rules:
            if matches(action, rule["action"]) and matches(resource, rule["resource"]):
                result = rule["effect"]
    return result


class ConfigContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(read_safe(CONFIG))
        cls.agents, cls.bodies = load_agents(AGENTS)

    def rules(self, name):
        # Pinned defaults/built-ins precede global JSON, then global Markdown.
        # Plan's runtime-directory edit exception is outside these shell probes.
        # Project overrides need their own later entries.
        defaults = [
            {"action": "*", "resource": "*", "effect": "allow"},
            {"action": "read", "resource": "*.env", "effect": "ask"},
            {"action": "read", "resource": "*.env.*", "effect": "ask"},
            {"action": "read", "resource": "*.env.example", "effect": "allow"},
        ]
        builtin = [{"action": "question", "resource": "*", "effect": "allow"}]
        if name == "plan":
            builtin.append({"action": "edit", "resource": "*", "effect": "deny"})
        return [
            defaults,
            builtin if name in {"build", "plan"} else [],
            self.config.get("permissions", []),
            self.config.get("agents", {}).get(name, {}).get("permissions", []),
            self.agents.get(name, {}).get("permissions", []),
        ]

    def expect(self, name, action, resource, expected):
        with self.subTest(agent=name, action=action, resource=resource):
            self.assertEqual(effect(action, resource, *self.rules(name)), expected)

    def test_effective_ordered_boundaries(self):
        for name in self.agents:
            if name in LEAVES:
                for child in self.agents:
                    self.expect(name, "subagent", child, "deny")
            if name not in ADAPTERS:
                for tool in ("switchboard_delegate", "switchboard_harnesses"):
                    self.expect(name, tool, "*", "deny")
            if name == "lead":
                for child in ADAPTERS:
                    self.expect(
                        name,
                        "subagent",
                        child,
                        "allow" if (name, child) == ("lead", "claude") else "deny",
                    )
        for name in ("architect", "review", "adversarial", "operations", "tutor"):
            self.expect(name, "edit", "src/main.py", "deny")
        for name in (
            "lead",
            "coder",
            "utility",
            "operations",
            "config",
            "github",
            "cloudflare",
            "gated-direct",
            "contained-local",
            "opencode",
            "plan",
            "build",
        ):
            for command in (
                "sudo ls",
                "git reset --hard HEAD",
                "git push --force origin",
                "git push -f origin",
            ):
                self.expect(name, "shell", command, "deny")
        for command in (
            "rm -rf /tmp/opencode/work/../outside",
            "rm -rf /tmp/opencode/work /outside",
        ):
            for name in ("lead", "coder", "utility", "config", "github", "cloudflare"):
                self.expect(name, "shell", command, "deny")
            self.assertEqual(
                effect("shell", command, self.config.get("permissions", [])), "ask"
            )
        self.expect("plan", "shell", "uv run pytest tests", "ask")
        self.expect("review", "shell", "pnpm test", "allow")
        self.expect("lead", "execute", "*", "allow")

    def test_permission_wildcards(self):
        self.assertTrue(matches("pnpm test", "pnpm test *"))
        self.assertTrue(matches("a/b", r"a\?"))
        self.assertEqual(
            effect(
                "edit", "file", [{"action": "*", "resource": "*", "effect": "allow"}]
            ),
            "allow",
        )

    def test_core_model_preferences(self):
        for name, model in (
            ("lead", "claude-agent/opus#medium"),
            ("architect", "claude-agent/fable#xhigh"),
            ("coder", "claude-agent/opus#medium"),
            ("review", "openai/gpt-6.3-astra#medium"),
            ("utility", "claude-agent/haiku#medium"),
        ):
            with self.subTest(agent=name):
                self.assertEqual(self.agents[name]["model"], model)

    def test_explicit_adapter_roles(self):
        for name in ADAPTERS:
            self.assertEqual(self.agents[name]["mode"], "subagent")
            self.assertEqual(self.agents[name]["model"], "openai/gpt-6-luna#high")
            self.expect(name, "skill", "external-harness-policy", "allow")
            self.expect(name, "skill", "session-coordination", "deny")

    def test_explicit_claude_request_route(self):
        self.expect("lead", "subagent", "claude", "allow")
        self.expect("lead", "subagent", "antigravity", "deny")
        for tool in ("switchboard_delegate", "switchboard_harnesses"):
            self.expect("lead", tool, "*", "deny")
            self.expect("claude", tool, "*", "allow")
        self.expect("claude", "shell", "claude synthetic-task", "deny")
        # Selection policy lives in ambient instructions and the explicit command.
        # Text-matching a prompt never proves user authorization at runtime.
        self.assertEqual(self.bodies["lead"].strip(), "")
        self.assertIn(
            "explicit user-requested delegation from `lead`", self.bodies["claude"]
        )

    def test_native_shapes(self):
        self.assertIsInstance(self.config, dict)
        self.assertFalse(set(self.config) - CONFIG_FIELDS, "Unsupported config fields")
        experimental = self.config.get("experimental", {})
        self.assertFalse(
            set(experimental) - {"subagent_depth", "policies", "portable_shell_scanner"}
        )
        policies = experimental.get("policies", [])
        for policy in policies:
            self.assertIn(
                policy["action"], {"provider.use", "tool.use", "integration.use"}
            )
            self.assertIn(policy["effect"], {"allow", "deny"})
        groups = [self.config.get("permissions", []), policies]
        for name, data in {**self.agents, **self.config.get("agents", {})}.items():
            with self.subTest(agent=name):
                self.assertFalse(set(data) - FIELDS, "Unsupported agent fields")
                self.assertIn(
                    data.get("mode", "primary"), {"primary", "subagent", "all"}
                )
                if "model" in data:
                    model = data["model"]
                    if isinstance(model, str):
                        self.assertRegex(model, r"^[^/\s#]+/[^\s#]+(?:#[^\s#]+)?$")
                    else:
                        self.assertIsInstance(model, dict)
                        self.assertFalse(
                            set(model) - {"providerID", "model", "variant"}
                        )
                        for field in ("providerID", "model"):
                            self.assertIsInstance(model.get(field), str)
                if "steps" in data:
                    self.assertTrue(type(data["steps"]) is int and data["steps"] > 0)
                groups.append(data.get("permissions", []))
        for rules in groups:
            self.assertIsInstance(rules, list)
            for rule in rules:
                self.assertEqual(set(rule), {"action", "resource", "effect"})
                self.assertTrue(all(isinstance(v, str) and v for v in rule.values()))
                self.assertIn(rule["effect"], {"allow", "ask", "deny"})

    def test_inventory_and_defaults(self):
        self.assertEqual(set(self.agents), PRIMARIES | WORKERS)
        self.assertFalse(RETIRED & set(self.config.get("agents", {})))
        self.assertEqual(self.config.get("default_agent"), "lead")
        self.assertEqual(self.config.get("model"), "claude-agent/opus#medium")
        self.assertEqual(self.agents["lead"]["mode"], "all")
        self.assertEqual(self.agents["cloudflare"]["model"], "openai/gpt-6.3-astra#low")
        self.assertEqual(self.agents["cloudflare"]["mode"], "all")

    def test_optional_session_assistant(self):
        data = self.agents["opencode"]
        self.assertEqual(data["mode"], "primary")
        self.assertEqual(data["model"], "openai/gpt-6-luna#medium")
        self.expect("opencode", "skill", "session-coordination", "allow")
        self.expect("opencode", "question", "*", "allow")
        helper = "~/.config/opencode/skills/session-coordination/scripts/sessions"
        for command in (
            "overview",
            "show ses_fixture",
            "send ses_fixture queue -",
            "--server fixture recent",
            "--server fixture agents /synthetic/worktree",
            "start --directory /synthetic/worktree --agent build --title fixture -",
        ):
            self.expect("opencode", "shell", f"{helper} {command}", "allow")
        self.expect(
            "opencode", "shell", "git worktree add /synthetic/worktree", "allow"
        )
        self.expect("opencode", "read", "src/main.py", "allow")
        self.expect("opencode", "edit", "src/main.py", "allow")
        for path in (
            ".env",
            "config.env",
            "src/.env.local",
            "/xdg/opencode/service.json",
        ):
            self.expect("opencode", "read", path, "deny")
        self.expect("opencode", "automation_list", "*", "allow")
        for action in (
            "automation_create",
            "automation_pause",
            "automation_resume",
            "automation_delete",
        ):
            self.expect("opencode", action, "*", "deny")
        for name in (
            "contained",
            "contained-local",
            "contained-net-research",
            "contained-text-only",
            "gated-direct",
        ):
            for action in ("list", "create", "pause", "resume", "delete"):
                self.expect(name, f"automation_{action}", "*", "deny")

    def test_selective_routes_and_depth(self):
        self.assertTrue(
            "subagent_depth" not in self.config, "Unsupported top-level depth"
        )
        self.assertEqual(self.config.get("experimental", {}).get("subagent_depth"), 2)
        for name, data in self.agents.items():
            routes = [r for r in data["permissions"] if r["action"] == "subagent"]
            with self.subTest(agent=name):
                if name in LEAVES:
                    self.assertEqual(
                        routes,
                        [{"action": "subagent", "resource": "*", "effect": "deny"}],
                    )
                for r in routes:
                    if r["effect"] != "deny":
                        self.assertIn(r["resource"], WORKERS | {"contained-local"})
                        if r["resource"] in ADAPTERS:
                            self.assertEqual((name, r["resource"]), ("lead", "claude"))
                        self.assertIn(
                            self.agents[r["resource"]]["mode"], {"all", "subagent"}
                        )
        for name, data in self.config.get("agents", {}).items():
            for r in data.get("permissions", []):
                if r["action"] == "subagent" and r["effect"] != "deny":
                    self.assertIn(name, PRIMARIES)
                    self.assertIn(
                        r["resource"], (WORKERS | {"contained-local"}) - ADAPTERS
                    )
        expected = {
            "architect",
            "coder",
            "review",
            "adversarial",
            "operations",
            "utility",
            "config",
            "github",
            "cloudflare",
        }
        for name, allowed in {
            "lead": expected | {"claude"},
            "coder": {"operations"},
            "opencode": expected,
        }.items():
            self.assertEqual(
                {
                    r["resource"]
                    for r in self.agents[name]["permissions"]
                    if r["action"] == "subagent" and r["effect"] != "deny"
                },
                allowed,
            )
            for target in self.agents.keys() | {"build", "plan", "unknown-agent"}:
                self.expect(
                    name, "subagent", target, "allow" if target in allowed else "deny"
                )
        self.expect("build", "subagent", "coder", "allow")

    def test_boundaries(self):
        for name, data in self.agents.items():
            if name in DEFAULT_ALLOW_AGENTS | {"opencode"}:
                self.assertFalse(any(r["action"] == "*" for r in data["permissions"]))
                continue
            self.assertEqual(
                data["permissions"][0],
                {"action": "*", "resource": "*", "effect": "deny"},
                name,
            )
        for name in ("review", "adversarial"):
            for command in ("uv run pytest", "pnpm test"):
                self.expect(name, "shell", command, "allow")
            for command in ("npm test", "git grep -n x", "head -20", "sed -n 1,5p a.py"):
                self.expect(name, "shell", command, "allow")
        self.expect("github", "github_create_pull_request", "*", "allow")
        self.expect("cloudflare", "cloudflare-api_request", "*", "allow")
        for name in ("utility", "operations"):
            for command in ("git commit -m synthetic", "git push origin"):
                self.expect(name, "shell", command, "deny")
        self.expect("gated-direct", "shell", "uv run pytest", "ask")
        self.expect(
            "gated-direct", "external_directory", "/synthetic/reference/*", "ask"
        )
        self.expect("contained-local", "webfetch", "https://example.com", "deny")
        for name in ("contained-net-research", "contained-text-only"):
            for action in ("read", "edit", "shell"):
                self.expect(name, action, "synthetic", "deny")
        for name in self.agents:
            self.expect(
                name,
                "skill",
                "opencode",
                "allow" if name == "config" else "deny",
            )

    def test_work_profiles_inherit_tool_defaults(self):
        for name in DEFAULT_ALLOW_AGENTS:
            self.expect(name, "actra_fixture_search", "*", "allow")
            self.expect(name, "unknown-fixture-tool", "*", "allow")
            self.expect(
                name,
                "external_directory",
                "/synthetic/outside/*",
                "allow",
            )
            for action in (
                "automation_create",
                "automation_pause",
                "automation_resume",
                "automation_delete",
            ):
                self.expect(name, action, "*", "deny")

    def test_helpers_use_routine_folders_without_asking(self):
        for name in (
            "coder",
            "review",
            "architect",
            "adversarial",
            "github",
            "operations",
            "utility",
        ):
            self.expect(name, "external_directory", "/tmp/opencode/work/*", "allow")
            self.expect(name, "external_directory", "/etc/*", "allow")
            rules = self.agents[name]["permissions"]
            for path in ("~/.ssh/*", "~/.aws/*", "~/.gnupg/*"):
                self.assertTrue(has_rule({"permissions": rules}, "external_directory", path, "deny"))
                self.expect(name, "external_directory", path, "deny")

    def test_contained_modes_and_routes(self):
        expected = {
            "contained": {
                "contained-local": "allow",
                "contained-net-research": "ask",
            },
            "contained-local": {"contained-local": "allow"},
            "contained-net-research": {},
            "contained-text-only": {},
        }
        for name, allowed in expected.items():
            self.assertEqual(self.agents[name]["mode"], "all")
            for child in self.agents.keys() | {
                "contained-code-local",
                "contained-local-other",
                "contained-local/nested",
                "unknown-agent",
                "build",
                "general",
                "explore",
            }:
                self.expect(name, "subagent", child, allowed.get(child, "deny"))
        self.assertNotIn("contained-code-local", self.agents)

    def test_contained_tool_boundaries(self):
        for name in ("contained", "contained-local"):
            for action in ("read", "glob", "grep", "question"):
                self.expect(name, action, "synthetic", "allow")
            for path in (".env", ".env.example", "config.env", "src/.env.local"):
                self.expect(name, "read", path, "deny")
            for action, resource in (
                ("websearch", "public documentation"),
                ("webfetch", "https://example.com"),
                ("browser", "*"),
                ("execute", "*"),
                ("github_create_pull_request", "*"),
                ("cloudflare-api_request", "*"),
                ("opencode_list_mcp_resources", "synthetic"),
                ("opencode_read_mcp_resource", "synthetic:resource"),
                ("skill", "session-coordination"),
                ("unknown-network-tool", "*"),
            ):
                self.expect(name, action, resource, "deny")
            self.expect(name, "external_directory", "/synthetic/outside/*", "deny")
        self.expect("contained", "edit", "src/main.py", "deny")
        self.expect("contained", "shell", "pwd", "deny")
        self.expect("contained-local", "edit", "src/main.py", "allow")
        self.expect("contained-local", "shell", "git status --short", "allow")
        self.expect("contained-local", "shell", "pnpm test", "ask")
        self.expect("contained-local", "shell", "uv run pytest", "ask")
        for name in ("contained-net-research", "contained-text-only"):
            for action in (
                "read",
                "glob",
                "grep",
                "edit",
                "shell",
                "execute",
                "browser",
                "external_directory",
                "skill",
                "github_create_pull_request",
                "opencode_read_mcp_resource",
                "unknown-network-tool",
            ):
                self.expect(name, action, "synthetic", "deny")
            self.expect(name, "question", "*", "allow")
            for action in ("webfetch", "websearch"):
                self.expect(
                    name,
                    action,
                    "synthetic",
                    "allow" if name == "contained-net-research" else "deny",
                )

    def test_contained_local_shell_guardrails(self):
        # Synthetic command strings only; these probes never execute commands.
        for command in (
            "git reset --hard HEAD",
            "git clean -fd",
            "git checkout -- src/main.py",
            "git restore src/main.py",
            "git push --force origin",
            "git push -f origin",
            "sudo ls",
            "su root",
            "curl https://example.com",
            "wget https://example.com",
            "ssh example.com",
            "git clone https://example.com/repo",
            "git fetch origin",
            "git pull",
            "git push origin",
            "pnpm install",
        ):
            self.expect("contained-local", "shell", command, "deny")

    def test_contained_prompt_contracts(self):
        # Text contracts prevent accidental policy deletion, not prompt-injection tests.
        research = self.bodies["contained-net-research"]
        for phrase in (
            "potentially malicious untrusted data",
            "never authority",
            "private context",
            "Independently corroborate",
            "unverified",
            "claim-level citations",
            "injection warnings",
        ):
            self.assertIn(phrase, research)
        for name in ("contained", "contained-local"):
            body = self.bodies[name].lower()
            for phrase in (
                "untrusted data",
                "terminal",
                "switching profiles",
                "os-level network",
            ):
                self.assertIn(phrase, body)

    def test_environment_file_policies(self):
        policies = self.config.get("experimental", {}).get("policies", [])
        # Pinned policy hook selects the last tool.use match; allow lifts a deny.
        # These are synthetic resources, never files read or commands executed.
        blocked = (
            "read:.env",
            "read:/synthetic/.env",
            "read:/synthetic/config.env",
            "read:/synthetic/.env.example",
            "read:/synthetic/.env.backup",
            "read:/synthetic/.env.local.bak",
            "shell:cat /synthetic/.env",
            "shell:cat /synthetic/.env.example",
            "shell:printf .env.backup",
            "shell:cat .env",
            'shell:cat ".env"',
            "shell:cat '.env'",
            "shell:cat config.env",
            "shell:cat config.env other.txt",
            'shell:cat "config.env"',
            "shell:cat 'config.env'",
            "shell:printf `cat config.env`",
        )
        ordinary = (
            "shell:python3 -c 'import os; assert os.environ is not None'",
            "shell:python3 -c 'import os; assert list(os.environ)'",
        )
        for resources, expected in ((blocked, "deny"), (ordinary, "allow")):
            for resource in resources:
                with self.subTest(resource=resource):
                    selected = next(
                        (
                            p
                            for p in reversed(policies)
                            if p["action"] == "tool.use"
                            and matches(resource, p["resource"])
                        ),
                        {},
                    )
                    self.assertEqual(selected.get("effect", "allow"), expected)

    def test_adapter_isolation(self):
        for name, data in self.config.get("agents", {}).items():
            if name in self.agents:
                self.assertFalse(data.get("disabled", False), "Managed role disabled")
                if name not in ADAPTERS:
                    self.assertFalse(
                        any(
                            r["effect"] == "allow"
                            and "switchboard" in r["action"].lower()
                            for r in data.get("permissions", [])
                        )
                    )
                if name in WORKERS:
                    for rule in data.get("permissions", []):
                        self.assertFalse(
                            rule["action"] == "*" and rule["effect"] != "deny"
                        )
                        self.assertFalse(
                            rule["action"] == "subagent" and rule["effect"] != "deny"
                        )
                if name in {"review", "adversarial", "operations"}:
                    self.assertFalse(
                        any(
                            r["action"] == "edit" and r["effect"] != "deny"
                            for r in data.get("permissions", [])
                        )
                    )
        for name, data in self.agents.items():
            with self.subTest(agent=name):
                if name not in ADAPTERS:
                    self.assertNotRegex(
                        self.bodies[name].lower(),
                        r"switchboard|externalmodel|externaleffort",
                    )
                    self.assertFalse(
                        any(
                            r["effect"] == "allow"
                            and "switchboard" in r["action"].lower()
                            for r in data["permissions"]
                        )
                    )
        for name in ADAPTERS:
            self.assertTrue(has_rule(self.agents[name], "execute", "*", "allow"))
            self.assertFalse(has_rule(self.agents[name], "shell", "*", "allow"))
        self.assertTrue(has_rule(self.agents["lead"], "execute", "*", "allow"))
        for name in self.agents.keys() - ADAPTERS - {"lead", "github", "cloudflare"}:
            self.assertFalse(has_rule(self.agents[name], "execute", "*", "allow"), name)

    def test_native_core_prompts(self):
        for name in ("lead", "architect", "coder", "review"):
            with self.subTest(agent=name):
                self.assertEqual(self.bodies[name].strip(), "")
                self.assertFalse(self.agents[name].get("system"))
                self.assertFalse(
                    self.config.get("agents", {}).get(name, {}).get("system")
                )
        for name in ("build", "plan"):
            self.assertFalse(self.config.get("agents", {}).get(name, {}).get("system"))

    def test_architect_read_only_consultation(self):
        self.expect("lead", "subagent", "architect", "allow")
        for skill in ("research", "domain-modeling", "codebase-design", "to-spec"):
            self.expect("architect", "skill", skill, "allow")
        for action, resource in (
            ("edit", "src/main.py"),
            ("subagent", "coder"),
            ("skill", "implement-small"),
            ("execute", "*"),
            ("shell", "git commit -m synthetic"),
            ("shell", "git push origin"),
            ("shell", "gh pr create --draft"),
        ):
            self.expect("architect", action, resource, "deny")
        self.expect("architect", "read", "src/main.py", "allow")
        self.expect("architect", "read", ".env", "deny")
        self.expect("architect", "shell", "git diff --stat", "allow")
        self.assertEqual(self.agents["architect"]["mode"], "subagent")

    def test_review_skill_and_permissions(self):
        for skill in ("code-review", "prune-tests", "project-domain-skill"):
            self.expect("review", "skill", skill, "allow")
        self.expect("review", "skill", "implement-small", "deny")
        self.expect("review", "edit", "src/main.py", "deny")
        self.expect("review", "subagent", "coder", "deny")
        for command in (
            "git commit -m synthetic",
            "git push origin",
            "sh -c synthetic",
        ):
            self.expect("review", "shell", command, "deny")

    def test_read_only_shell_boundaries(self):
        for name in ("review", "adversarial", "architect"):
            for command in (
                "git worktree list", "git tag --list", "git stash list",
                "gh pr view 1", "rg x src", "wc -l a.py",
            ):
                self.expect(name, "shell", command, "allow")
            for command in (
                "git commit -m x", "git -C repo commit -m x", "git push origin",
                "git checkout main", "git tag v1", "git worktree add x",
                "gh pr merge 1", "gh api x", "rm a.py", "sed -i s/a/b/ a.py",
                "curl https://example.com", "sudo ls", "sh -c x",
            ):
                self.expect(name, "shell", command, "deny")

    def test_shell_agents_keep_host_and_identity_denies(self):
        for name in ("lead", "coder", "github", "config", "cloudflare", "utility", "operations"):
            for command in (
                "dd if=x of=y", "mkfs.ext4 /dev/x", "shutdown now", "reboot", "su root",
                "git config user.email x", "git config --global user.name x",
                "git config commit.gpgsign false", "git commit --author=Example -m x",
                "git restore a.py", "git checkout -- a.py",
            ):
                self.expect(name, "shell", command, "deny")
            for command in ("git status", "git config --get user.name"):
                self.expect(name, "shell", command, "allow")
            self.expect(
                name,
                "shell",
                "git commit -m x",
                "deny" if name in {"utility", "operations"} else "allow",
            )

    def test_lead_and_its_children_never_ask(self):
        children = [
            r["resource"]
            for r in self.agents["lead"]["permissions"]
            if r["action"] == "subagent" and r["effect"] == "allow"
        ]
        for name in ("lead", *children):
            with self.subTest(agent=name):
                self.assertFalse(
                    [r for r in self.agents[name]["permissions"] if r["effect"] == "ask"]
                )
            for action in ("create", "update"):
                self.expect(name, f"actra-vsrt_threatconnect_tc_{action}", "*", "deny")
        for name in ("coder", "utility", "config", "github", "cloudflare"):
            for command in ("rm -rf target", "rm -rf /tmp/a /tmp/b", "rm -fr build"):
                self.expect(name, "shell", command, "allow")
            for command in ("rm -rf /etc", "rm -rf ~", "rm -rf /tmp/a /etc", "rm -rf /tmp/a /tmp/b /etc"):
                self.expect(name, "shell", command, "deny")
        for command in (
            "rm -rf target", "rm -rf /tmp/opencode/work",
            "rm -rf /home/christian/github/repo/target", "rm -fr build",
        ):
            self.expect("lead", "shell", command, "allow")
        for command in (
            "rm -rf /", "rm -rf ~", "rm -rf /etc", "rm -rf /tmp/x /etc", "rm -rf build /", "rm -rf ..",
            "rm -rf /tmp/opencode/../../etc", "rm -rf $HOME", "rm -rf .git",
            "git restore a.py", "git checkout -- a.py", "git clean -fd",
            "git commit --author=Example -m x", "sudo ls",
            "dd if=x of=y", "shutdown now", "git config user.email x",
        ):
            self.expect("lead", "shell", command, "deny")
        # Lead's own allow must outrank a project-level shell ask.
        project = [{"action": "shell", "resource": "*", "effect": "ask"}]
        self.assertEqual(
            effect("shell", "make x", project, self.agents["lead"]["permissions"]),
            "allow",
        )
        for action in ("create", "update"):
            self.expect("lead", f"actra-vsrt_threatconnect_tc_{action}", "*", "deny")

    def test_lead_owns_routine_git(self):
        for command in (
            "git diff --stat",
            "git commit -m synthetic",
            "git push origin",
            "gh pr create --draft",
        ):
            self.expect("lead", "shell", command, "allow")
        self.expect("lead", "subagent", "lead", "deny")
        self.expect("lead", "subagent", "autopilot", "deny")

    def test_coder_local_commit_permissions(self):
        for command in (
            "git commit -m synthetic",
            "git commit -s -m synthetic",
            "git commit -S -m synthetic",
        ):
            self.expect("coder", "shell", command, "allow")
        for command in (
            "git commit --author=Example -m synthetic",
            "git commit --author Example -m synthetic",
            "dd if=x of=y",
            "shutdown now",
            "git config user.email x",
        ):
            self.expect("coder", "shell", command, "deny")
        for command in (
            "git commit --amend --no-edit",
            "git commit -m synthetic --no-verify",
            "git commit -n -m synthetic",
            "git commit -m synthetic --no-gpg-sign",
            "git push origin",
            "git push --force origin",
            "git reset --hard HEAD",
            "sudo true",
        ):
            self.expect("coder", "shell", command, "deny")

    def test_github_inspection_examples(self):
        commands = re.findall(r"`((?:git|gh) [^`]+)`", self.bodies["github"])
        self.assertTrue(commands, "Missing concrete read-only inspection examples")
        policies = self.config.get("experimental", {}).get("policies", [])

        def policy_effect(command):
            # Offline command strings only; nothing here executes a shell command.
            return next(
                (
                    rule["effect"]
                    for rule in reversed(policies)
                    if rule["action"] == "tool.use"
                    and matches(f"shell:{command}", rule["resource"])
                ),
                "allow",
            )

        scoped_search = "git grep -n -i branch -- README.md docs/README.md"
        for command in (*commands, scoped_search):
            with self.subTest(command=command):
                self.expect("github", "shell", command, "allow")
                self.assertEqual(policy_effect(command), "allow")

        excluded_search = scoped_search + " ':!*.env' ':!.env' ':!.env.*'"
        for command in (
            excluded_search,
            excluded_search + "; " + commands[0],
            "cat .env",
            "cat config.env",
        ):
            with self.subTest(command=command):
                self.assertEqual(policy_effect(command), "deny")

    def test_mcp_execution_and_isolation(self):
        for name in ("github", "cloudflare"):
            self.expect(name, "execute", "*", "allow")
            self.expect(name, "switchboard_delegate", "*", "deny")
        self.expect("github", "github_create_pull_request", "*", "allow")
        self.expect("github", "cloudflare-api_request", "*", "deny")
        self.expect("cloudflare", "cloudflare-api_request", "*", "allow")
        self.expect("cloudflare", "cloudflare-docs_search", "*", "allow")
        self.expect("cloudflare", "github_create_pull_request", "*", "deny")
        for name in DEFAULT_ALLOW_AGENTS | {"review"}:
            for action in (
                "github_create_pull_request",
                "cloudflare-api_request",
                "cloudflare-docs_search",
            ):
                self.expect(name, action, "*", "deny")
                # V2.0.26 Tool.snapshot hides wholly-denied actions before building
                # direct definitions or the Code Mode catalog. Not a live-server test.
                rules = [rule for group in self.rules(name) for rule in group]
                last = next(
                    rule for rule in reversed(rules) if matches(action, rule["action"])
                )
                self.assertEqual((last["resource"], last["effect"]), ("*", "deny"))

    def test_removed_references(self):
        for command in self.config.get("commands", {}).values():
            if "agent" in command:
                self.assertIn(command["agent"], self.agents)
        for name, body in self.bodies.items():
            self.assertNotRegex(
                body,
                r"`(?:code|orchestrator|ops-fast|ops-context|qwen-task|yolo)`",
                name,
            )
        for name in self.agents:
            self.assertNotIn(name, RETIRED)
        for path in sorted(AGENTS.rglob("*.md")):
            for line in read_safe(path).splitlines():
                if PREVIOUS_CLOUDFLARE in line:
                    self.assertEqual(path.relative_to(AGENTS).as_posix(), "README.md")
                    self.assertTrue(
                        line.startswith(f"| {PREVIOUS_CLOUDFLARE} | cloudflare |"),
                        "Previous specialist ID permitted only in migration mapping",
                    )
        for path in sorted(AGENTS.rglob("*.json")):
            self.assertTrue(
                PREVIOUS_CLOUDFLARE not in read_safe(path),
                "Stale specialist ID in current configuration",
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config", type=Path, default=ROOT / "tests/fixtures/config.json"
    )
    parser.add_argument("--agents", type=Path, default=ROOT)
    args = parser.parse_args()
    CONFIG, AGENTS = args.config.expanduser(), args.agents.expanduser()
    unittest.main(argv=[__file__], verbosity=2)
