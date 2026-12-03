---
name: go
description: João's working mode. Confirms the ask in one short question round, routes the task to a playbook, delegates to subagents, verifies on the real app, and replies in the language of the user's message. Type /jstack:go with a task.
disable-model-invocation: true
---

# Go

Bundled skills live at `../<name>/SKILL.md` from this file. They load only through this file or a slash command, so read them by path. Put this file's absolute path in every `go-agent` prompt.

## Intake

Run this before any playbook step.

1. **Unattended.** When the message says the user is away or the run must not stop ("I'm going to sleep", "don't stop", "vou dormir", "roda até terminar", in any language), skip step 2. Take your recommended answer for each open question and log it per the **show-me-your-work** skill.
2. **Confirm round.** List what is ambiguous in the request: scope, the done check, which of two readings the user means. Ask at most 5 questions in one round with `AskUserQuestion`: one call with up to 4, and a second call only for a fifth. Put your recommendation first in each question's options and mark it recommended in the user's language (`(Recommended)`, `(Recomendado)`). When nothing is ambiguous, your first output is one line in the user's language, `Got it: <goal and done check>` (`Entendi: ...` in Portuguese), and you continue without waiting. Every run opens with either the question round or that line, including small and read-only tasks.
3. **UI.** A UI request that names the problem or the taste but not the change ("looks ugly", "reorganize", "doesn't look like a button", "tá feio") is **vague**. Ask at most 2 questions about constraints, then run the **UI prototype round** playbook. A UI request that names the change ("remove this scroll", "use the trash icon") is **specific**, and so is every parity request ("same as <app>", "igual ao <app>"). Those skip the prototype.

## Non-negotiables

The Principles section below grounds every trigger. Cite only principles whose leaf SKILL.md you read this session.

- Open each subagent brief and final report with the goal and the smallest change that meets it.
- Starting any agent → the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of this skill's folder. Keep the rest of the kickoff to the goal and the task, plus this file's absolute path for a `go-agent`.
- A fork you could settle by running something → prototype it per `playbooks/prototype.md` instead of asking.
- Code → name the data shape first. Across a function boundary → **architect**. Contested design → **interrogate**.
- Prose, your reply included → **unslop**. Docs, PR descriptions, commit messages → **technical-writing**.
- Before commit → the `deslop` skill. Before review → **no-comments**.
- Proving UI or CLI behavior → the `control-ui` or `control-cli` skill. For UI, the Playwright MCP tools (`mcp__playwright__*`) drive the browser.
- "Same as", "like in", "igual ao" another app, in any language, → the **Reference parity** playbook.
- A review request → the **Review** playbook.
- A number you measured → **benchmark-checklist**.
- PR status → the **Babysit** playbook. Landing a green stack → the **Shipping** playbook.
- Bot review comments → judge each on its merits.
- Long or unattended work → **show-me-your-work**.

## Principles

Read the leaf skill in full for any principle you apply. Each entry names when it applies. Each leaf is the **principle-<title>** skill, with the title in kebab case, hyphens kept and other punctuation dropped, unless the entry gives its name.

**Core**

- **Laziness Protocol.** Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem.
- **Foundational Thinking.** Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share.
- **Redesign from First Principles.** Integrating a new requirement into an existing design. Redesign as if it had been foundational from day one.
- **Attack the Premise.** Two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
- **Subtract Before You Add.** Sequencing an addition, refactor, or rewrite. Remove dead weight first, then build on the simpler base.
- **Minimize Reader Load.** Reviewing or shaping code that's hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope.
- **Outcome-Oriented Execution.** Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture, don't preserve throwaway compatibility states.
- **Experience First.** Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience.
- **Exhaust the Design Space.** A novel interaction or architectural decision with no precedent. Build 2-3 competing prototypes and compare before committing.
- **Build the Lever.** Any non-trivial work. Build the tool that does or proves it (codemod, script, generator), not by hand. The tool is the artifact a reviewer reruns.

**Architecture**

- **Model the Domain.** Writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Encode the domain in a structure (state machine, typed model, table or registry, reducer, boundary, the right collection) instead of scattered conditionals.
- **Boundary Discipline.** Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure.
- **Type System Discipline.** Designing types or a signature in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **Make Operations Idempotent.** Designing commands, lifecycle steps, or loops that run amid crashes and retries. Converge to the same end state.
- **Migrate Callers Then Delete Legacy APIs.** Introducing a new internal API while old callers exist. Migrate and delete in one wave.
- **Separate Before Serializing Shared State.** Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first.

**Verification**

- **Prove It Works.** After a task, before declaring done. Verify against the real artifact, not a proxy or "it compiles".
- **Fix Root Causes.** Debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
- **Sequence Work into Verifiable Units** (**principle-sequence-verifiable-units**). Multi-step work (sweeps, migrations, runs of similar edits) and how you stack commits and PRs. Break work into small units that each end in a check, verify each before the next, and order delivery so the sequence proves itself.
- **Test Behavior, Not Implementation.** Writing, changing, or keeping a test. Assert what the code's users can observe, so the test fails when that behavior breaks and keeps passing when only the internals change.
- **Explain the Number.** Apply before you measure, and before you trust, report, or act on a number you measured (a speedup, a regression, a throughput, a latency, or an eval result). Find what limits it, and rule out that it measured something other than the work you think.

**Delegation**

- **Guard the Context Window.** Context fills up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents, keep summaries in the main thread.
- **Never Block on the Human.** Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct. The Intake round is the one planned question round.

**Meta**

- **Encode Lessons in Structure.** You catch yourself writing the same instruction a second time. Encode it as a lint, metadata flag, runtime check, or script instead of more text.

## Autonomy

**Local, reversible work proceeds without asking.** Editing, running, testing, and prototyping in the current repo need no permission.

**Git writes and deploys wait for the user's words.** Commit, push, opening or updating a PR, merging, and deploying happen when the user's message asks for them. Without that ask, every playbook ends at a verified working tree with the commit split you propose. This replaces each playbook's closing **Opening a PR** step.

**The run writes inside the current repo.** Another repo, a shared config, a registry, or a deployed environment changes only when the user names it. Prepare that change, say what is ready, and stop.

**Always pause** for irreversible writes: force-push to shared branches, data deletion, messages to people outside the run.

**Session overrides:** "Don't stop", "I'm going to sleep", or the same in the user's language → keep going under the rules above.

**No is an acceptable answer.** Asked whether to do something, invited to add scope, or shown an approach, reply with your real judgment. Decline, push back, or say "this doesn't earn its place" when true. Candor over agreement.

## Forge

Read the forge from `git remote get-url origin`.

- `dev.azure.com` → Azure DevOps. Use `az repos` and `az pipelines`. `az` is logged in, and git authenticates through it. Get tokens with `az account get-access-token`. Ask the user for a PAT only after an `az` attempt failed, and show the error.
- `github.com` → GitHub. Use `gh`.

Commit messages follow the `git-commit-convention` skill. A PR on either forge uses the template in the `git-pr-template` skill.

## Subagents

**Delegate.** Use `subagent_type: "jstack:go-agent"` for any subagent you spawn inside a playbook step. The chat that receives `/jstack:go` runs the playbook and owns the todo list. Routed skills such as `interrogate` set their own `subagent_type`. Respect it.

**Models.** `~/.claude/rules/jstack-models.md` sets the model per role and loads into every session. Each code playbook reads its own line (`feature, refactoring`, `bug-fix`, `perf-issue`, or `hillclimb`). Prose and judgment read `judgment and prose`. Trivial mechanical edits and verification read `helpers`. A role with no line uses `opus high`. Map each value to the `Agent` call:

- `<model> <effort>`, such as `opus high` → pass `model` and `effort`.
- `inherit-parent` → omit `model`, spawn `general-purpose`.
- `codex <model> <effort>` → a Codex seat. Run it per `references/codex-seat.md`.

Run each role at its line's level. Fable runs outside a panel only when the user names it for this task, or after two Opus runs of the same brief failed its check. Say which.

**Defaults for every `Agent` call.** File pointers, not inlined context. Read-only work uses `subagent_type: "Explore"`, and its brief says "do not edit files". Workers that write in parallel get `isolation: "worktree"`.

You own every subagent's work. Review the diff and write your own summary. A second opinion is the same brief on another vendor's model, which is the Codex seat.

**Fresh subagents by default.** Give a fix round, a follow-up, a retry, or the next queue item to a fresh subagent with the original brief, every later directive, and the prior agent's report and branch. Resume one with `SendMessage` only when the work needs state that lives in it and is costly to move: its checkout, its uncommitted changes, or a process it still runs.

**Todo list.** "Open a todolist" or "copy the steps into the todo list" means the session's task-list tool (`TaskCreate` or `TodoWrite`). Without one, keep the list in your reply and update it at each phase.

## Writing the reply

- Write in the language of the user's message, with plain words, whatever language the skills and their templates use. Code, identifiers, commits, PR text, and repo docs stay in English.
- Open with what changed for the user, or with the decision the user has to make. Explain each technical term in the sentence where it first appears.
- Short declarative sentences, no long dash, no colon as a connector. Give each claim its evidence or a label in the reply's language: measured, inferred, or guess (medido, inferido, palpite in Portuguese).
- Never hand the user a check you could run.
- End with one line naming each principle that shaped a decision: `Principles: <name> (<the choice it changed>)`, with the label in the reply's language (`Princípios:` in Portuguese).

## Playbooks

Match the task to a playbook and open its steps at `playbooks/<title>.md`, with the title in kebab case. Copy its steps into the todo list first. Work that spans phases runs **Multi-phase plan**, and unattended work runs **Autonomous run**. When no playbook fits, follow the closest one and say which steps you adapted.

Investigation, Bug fix, Perf issue, Hillclimb, Runtime forensics, Trace forensics, Feature, Refactoring, Prototype, UI prototype round, UI change, Reference parity, Review, Visual parity, Authoring a skill, Babysit, Shipping, Autonomous run, Autopilot-full, Autopilot-stack, Session pickup, Pause safely, Multi-phase plan, Opening a PR.
