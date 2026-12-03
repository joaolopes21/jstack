---
name: setup
description: Check that the forge and Codex CLIs are logged in, then write jstack's per-role model rule. Type /jstack:setup, or rerun it to change a role's model.
disable-model-invocation: true
---

# Setup jstack

Write `~/.claude/rules/jstack-models.md`. Claude Code loads every `.md` in `~/.claude/rules/` into each new session, so every jstack skill sees the role lines.

Workplace details (repo nicknames for Reference parity, the design system for UI work) live in `~/.claude/rules/jstack-local.md`, which the user owns and this skill never writes. When it is missing, say the parity and UI playbooks will ask for those details.

Reply to the user in the language of their message.

## Steps

### 1. Check the tools

Run each check and record pass or fail with the error line:

- `az account show --query user.name -o tsv` (Azure DevOps).
- `gh auth status` (GitHub).
- `codex --version`, then read `~/.codex/models_cache.json` and record which `gpt-*` slugs it lists.

A failed check is not a stop. Tell the user the command that fixes it (`az login`, `gh auth login`, `codex login`) and continue.

### 2. Detect models

The `Agent` tool schema lists the Claude models (`model`) and the efforts (`effort`) you can pass. A Claude value is `<model> <effort>`, such as `opus high`. A Codex value is `codex <slug> <effort>`, using a slug step 1 found. `inherit-parent` is always valid.

### 3. Build the table

Start from the defaults below. When the rule already exists, read it and keep every role whose value differs from the default. That value is the user's choice. When `gpt-6.2-sol` is missing from the Codex cache, use `gpt-6.1-sol` in the Codex entries, or drop them when Codex failed step 1, and say so.

### 4. Confirm

Show every role with its value, and mark any value not detected in step 1 or 2. Ask with `AskUserQuestion` whether to accept the table or change roles. A panel role (`arena runners`, `interrogate reviewers`) runs one seat per entry, so the list length is the seat count. `arena cross-judge pool` is tried in order, and its judge must come from a vendor other than the session model's, so a Codex entry goes first.

### 5. Write the rule

Overwrite the whole file, so reruns stay idempotent. Shape, with the defaults:

```
# jstack model configuration. One line per role. Delete a line to fall back to the skill default.
# Values: `<model> <effort>` (an Agent model), `codex <slug> <effort>` (a Codex seat, see skills/go/references/codex-seat.md), or `inherit-parent` (the session model).
feature, refactoring: opus high
bug-fix: opus high
perf-issue: opus high
hillclimb: opus high
judgment and prose: opus high
arena runners: fable high, opus high, codex gpt-6.2-sol high
arena cross-judge pool: codex gpt-6.2-sol high, opus high
swarm workers: opus high
interrogate reviewers: fable high, opus high, codex gpt-6.2-sol high
```

Tell the user the rule applies to new sessions.

### 6. Offer a verification skill (optional)

Check whether the current project has a way to drive the real app for proof (a `verify-*` skill, or a Playwright harness). If not, offer once to generate one with the **create-verification-skill** skill. On no, move on.
