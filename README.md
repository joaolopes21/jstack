<img alt="jstack: pstack's rigor, João's workflow" src="assets/banner.svg">

<p align="center">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-622106?style=flat-square">
  <img alt="version: 2.0.0" src="https://img.shields.io/badge/version-2.0.0-0135b1?style=flat-square">
  <img alt="skills: 52" src="https://img.shields.io/badge/skills-52-3c9a3c?style=flat-square">
  <img alt="playbooks: 22" src="https://img.shields.io/badge/playbooks-22-e0301e?style=flat-square">
  <img alt="principles: 24" src="https://img.shields.io/badge/principles-24-622106?style=flat-square">
</p>
<p align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-plugin-D97757?logo=claude&logoColor=white&style=flat-square">
  <img alt="Codex seat" src="https://img.shields.io/badge/Codex-gpt--6.2--sol-111111?style=flat-square">
  <img alt="Azure DevOps" src="https://img.shields.io/badge/Azure_DevOps-az-0078D4?style=flat-square">
  <img alt="GitHub" src="https://img.shields.io/badge/GitHub-gh-24292f?logo=github&logoColor=white&style=flat-square">
</p>

A personal fork of [pstack](https://github.com/cursor/plugins/tree/main/pstack) 0.15.48 by Lauren Tan, rebuilt for Claude Code. One command takes a task from a short confirm round to a change verified on the real app.

> [!NOTE]
> jstack does not track upstream pstack. Changes land here by hand.

## Install

```bash
/plugin marketplace add /home/joao/repos/jstack
/plugin install jstack@jstack
/jstack:setup
```

`/jstack:setup` checks that `az`, `gh`, and `codex` are logged in and writes `~/.claude/rules/jstack-models.md`.

> [!TIP]
> Claude Code reads the plugin straight from this folder. After you edit a skill, run `/reload-plugins`.

## Use

| Command | For |
|---|---|
| `/jstack:go <task>` | Any task that needs rigor. Confirms the ask, routes it to a playbook, writes the code itself, and verifies. |
| `/jstack:godeep <feature>` | Large features that need an ADR. Grills you first and waits for your go-ahead before any code. |
| `/jstack:help <question>` | Picks the skill or playbook for a task and hands back a prompt. |

Replies come in the language you write in. Skill files, code, commits, and PRs stay in English.

> [!WARNING]
> Commit, push, PR, and deploy happen only when you ask for them. Every playbook ends at a verified working tree with a proposed commit split.

### How `/jstack:go` runs

<img alt="How /jstack:go runs: request, ambiguous? yes leads to up to 5 questions, no leads to a Got it line, then playbook, one agent writes the code, verify on the real app, verified working tree, and commit, push and PR only when you ask" src="assets/flow-go.svg">

### Who does what

<img alt="This chat writes all the code and never splits a change across agents. An Explore agent only reads, for big searches. On review, a panel of Fable, Opus and Codex tries to break the change." src="assets/who-does-what.svg">

### `/jstack:go` and `/jstack:godeep`

<img alt="/jstack:godeep runs grill with docs, ADR and CONTEXT.md, your go-ahead, playbook, verify. /jstack:go goes from up to 5 questions straight to playbook and verify" src="assets/go-vs-godeep.svg">

## pstack and jstack

| | pstack | jstack |
|---|---|---|
| Runs in | Cursor, with an adapter for Claude Code | Claude Code only |
| Main command | `/poteto-mode` | `/jstack:go`, plus `/jstack:godeep` |
| Start of a run | Restates the goal and proceeds | One round of at most 5 questions, or a one-line "got it" restating the goal |
| Git | Commits liberally, opens a PR at the end | Only when you ask |
| Forge | GitHub | Azure DevOps (`az`) and GitHub (`gh`), read from `origin` |
| Commits and PRs | Its own format | `git-commit-convention` and `git-pr-template` |
| Who writes code | Subagents, plus `swarm` and `arena` fan-outs | One agent, the chat itself. Subagents only review or read |
| Review panel | Fable, Opus, Gemini | Fable, Opus, Codex `gpt-6.2-sol` |
| Review | `interrogate` | `code-review` and `interrogate` in one table |
| UI work | Prototype playbook | At least 3 options in the real app, opened in your browser, deleted after you pick |
| Matching another app | Visual parity (pixel diff for migrations) | Visual parity, plus Reference parity: ask for "same as &lt;app&gt;" and every difference from it is a bug to fix |

New playbooks: UI prototype round, UI change, Reference parity, Review. Removed: `make-bot-ui`, `statechart`, the formal verification skills, `ketchup-video`, `swarm`, `arena`, `figure-it-out`, the `go-agent` delegate, the Autopilot-full, Autopilot-stack, Eval, and Worktree cleanup playbooks, and the Cursor guide.

## License

MIT. See [LICENSE](LICENSE), which keeps the original copyright.
