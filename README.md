<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="jstack: pstack's rigor, shaped to João's workflow" src="assets/banner-light.svg">
</picture>

<p align="center">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-2ea44f">
  <img alt="version: 1.0.0" src="https://img.shields.io/badge/version-1.0.0-0969da">
  <img alt="skills: 55" src="https://img.shields.io/badge/skills-55-7c3aed">
  <img alt="playbooks: 24" src="https://img.shields.io/badge/playbooks-24-db2777">
  <img alt="principles: 24" src="https://img.shields.io/badge/principles-24-f97316">
</p>
<p align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-plugin-D97757?logo=claude&logoColor=white">
  <img alt="Codex seat" src="https://img.shields.io/badge/Codex-gpt--6.2--sol-111111">
  <img alt="Azure DevOps" src="https://img.shields.io/badge/Azure_DevOps-az-0078D4">
  <img alt="GitHub" src="https://img.shields.io/badge/GitHub-gh-24292f?logo=github&logoColor=white">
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
| `/jstack:go <task>` | Any task that needs rigor. Confirms the ask, routes it to a playbook, delegates, and verifies. |
| `/jstack:godeep <feature>` | Large features that need an ADR. Grills you first and waits for your go-ahead before any code. |
| `/jstack:help <question>` | Picks the skill or playbook for a task and hands back a prompt. |

Replies come in plain Portuguese. Skill files, code, commits, and PRs stay in English.

> [!WARNING]
> Commit, push, PR, and deploy happen only when you ask for them. Every playbook ends at a verified working tree with a proposed commit split.

### How `/jstack:go` runs

```mermaid
flowchart TD
  A([request]) --> B{ambiguous?}
  B -- yes --> C[up to 5 questions]
  B -- no --> D["Entendi: …"]
  C --> E[playbook]
  D --> E
  E --> F[subagents]
  F --> G[verify on the real app]
  G --> H([verified working tree])
  H -. you ask .-> I[commit · push · PR]

  classDef ask fill:#7c3aed,stroke:#5b21b6,color:#fff
  classDef work fill:#db2777,stroke:#9d174d,color:#fff
  classDef proof fill:#f97316,stroke:#c2410c,color:#fff
  classDef git fill:#2ea44f,stroke:#1a7f37,color:#fff
  class A,B,C,D ask
  class E,F work
  class G,H proof
  class I git
```

### `/jstack:go` and `/jstack:godeep`

```mermaid
flowchart TB
  subgraph go ["/jstack:go"]
    direction LR
    g1[up to 5 questions] --> g2[playbook] --> g3[verify]
  end
  subgraph deep ["/jstack:godeep"]
    direction LR
    d1[grill with docs] --> d2[ADR + CONTEXT.md] --> d3{{pode implementar}} --> d4[playbook] --> d5[verify]
  end
  go ~~~ deep
  style go fill:transparent,stroke:#7c3aed,stroke-width:2px
  style deep fill:transparent,stroke:#db2777,stroke-width:2px

  classDef ask fill:#7c3aed,stroke:#5b21b6,color:#fff
  classDef docs fill:#0969da,stroke:#0550ae,color:#fff
  classDef gate fill:#2ea44f,stroke:#1a7f37,color:#fff
  classDef work fill:#db2777,stroke:#9d174d,color:#fff
  classDef proof fill:#f97316,stroke:#c2410c,color:#fff
  class g1,d1 ask
  class d2 docs
  class d3 gate
  class g2,d4 work
  class g3,d5 proof
```

## pstack and jstack

| | pstack | jstack |
|---|---|---|
| Runs in | Cursor, with an adapter for Claude Code | Claude Code only |
| Main command | `/poteto-mode` | `/jstack:go`, plus `/jstack:godeep` |
| Start of a run | Restates the goal and proceeds | One round of at most 5 questions, or an `Entendi:` line |
| Git | Commits liberally, opens a PR at the end | Only when you ask |
| Forge | GitHub | Azure DevOps (`az`) and GitHub (`gh`), read from `origin` |
| Commits and PRs | Its own format | `git-commit-convention` and `git-pr-template` |
| Review panel | Fable, Opus, Gemini | Fable, Opus, Codex `gpt-6.2-sol` |
| Review | `interrogate` | `code-review` and `interrogate` in one table |
| UI work | Prototype playbook | At least 3 options in the real app, opened in your browser, deleted after you pick |
| Parity with another app | Pixel diff for migrations | Reference parity: "igual" means every difference is a defect |
| Replies | English | Plain Portuguese |

New playbooks: UI prototype round, UI change, Reference parity, Review. Removed: `make-bot-ui`, `statechart`, the formal verification skills, `ketchup-video`, the Eval and Worktree cleanup playbooks, and the Cursor guide.

## License

MIT. See [LICENSE](LICENSE), which keeps the original copyright.
