# jstack

A personal fork of [pstack](https://github.com/cursor/plugins/tree/main/pstack) 0.15.48 by Lauren Tan, rebuilt for Claude Code. It does not track upstream.

## Install

```bash
/plugin marketplace add /home/joao/repos/jstack
/plugin install jstack@jstack
/jstack:setup
```

`/jstack:setup` checks that `az`, `gh`, and `codex` are logged in and writes `~/.claude/rules/jstack-models.md`. After you edit a skill, run `/reload-plugins`.

## Use

- `/jstack:go <task>`. Confirms the ask in one round of at most 5 questions, routes the task to a playbook, delegates to subagents, and verifies on the real app. It ends at a verified working tree, and commits, pushes, or opens a PR only when you ask.
- `/jstack:godeep <feature>`. The go flow for large features. It grills you first, writes the ADR (`docs/adr/`) and glossary (`CONTEXT.md`) as decisions settle, and waits for your go-ahead before any code.
- `/jstack:help <question>`. Picks the skill or playbook for a task.

Replies come in plain Portuguese. Skill files, code, commits, and PRs stay in English.

## Changes from pstack

- **Claude Code only.** The Cursor adapter, Cursor tool names, model slugs, cloud agents, Bugbot setup, and Automations are gone.
- **Modes.** `poteto-mode` became `go`, with an intake question round. `godeep` is new.
- **Git.** Git writes and deploys wait for your words. Commits use the `git-commit-convention` skill and PRs use `git-pr-template`.
- **Forge.** Read from `origin`: `az` for Azure DevOps, `gh` for GitHub. Babysit, Shipping, and Autopilot run on both. The `watch-pr` watcher is GitHub-only, so Azure uses `az` passes under `/loop`.
- **Review.** A review runs the `code-review` skill and `interrogate` together and returns one table.
- **Panels.** `arena` and `interrogate` seat Fable, Opus, and a Codex seat (`gpt-6.2-sol`, see `skills/go/references/codex-seat.md`). The Codex seat is also the arena judge.
- **New playbooks.** UI prototype round, UI change, Reference parity, Review.
- **Removed.** `make-bot-ui`, `statechart`, the formal verification skills, `ketchup-video`, the Eval and Worktree cleanup playbooks, and the Cursor guide.

## License

MIT. See [LICENSE](LICENSE), which keeps the original copyright.
