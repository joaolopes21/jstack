---
name: help
description: Answers questions about jstack and picks the skill or playbook for a task, then hands back a prompt to send. Type /jstack:help with a question.
disable-model-invocation: true
---

# Help

Answer the user's question about jstack, hand them a prompt they can send, and link the file the answer came from. For a help question, don't start the work, because a jstack run spends real tokens. A message that asks for work is not a help question: read [`go`](../go/SKILL.md) and do the work under it.

Reply in the language of the user's message. Read the file you route to before you quote it.

## Start a task

`/jstack:go <task>` is the default. It asks at most 5 questions to confirm the ask, matches the task to a playbook, delegates to subagents, verifies on the real app, and ends at a verified working tree. It commits, pushes, or opens a PR only when the user asks. A good prompt states the goal and how to tell it's done. [`references/prompting.md`](references/prompting.md) says what to put in, and [`references/recipes.md`](references/recipes.md) has prompts to copy.

`/jstack:godeep <feature>` is for large features that need an ADR. It grills the user with the ADR and glossary written as decisions settle, waits for the user's go-ahead, then runs the go flow.

## Pick a skill

Name a skill directly only when the user wants more or less than the playbook gives.

| The user wants to | Skill |
|---|---|
| Do any non-trivial task with rigor | `/jstack:go` |
| Build a large feature that needs an ADR | `/jstack:godeep` |
| Check the agent understood the goal before it starts | `/jstack:in-your-own-words` |
| Get a prompt rewritten deeper before sending it | `/jstack:sharpen` |
| Learn the expert words for what they're building | `/jstack:reframe` |
| Know how code works, or where new code should live | `/jstack:how` |
| Know why code is shaped this way | `/jstack:why` |
| Understand a change or subsystem, explained plainly | `/jstack:teach` |
| Catch up on their recent work on a topic | `/jstack:recall` |
| Catch up on this chat since their last message | `/jstack:ketchup` |
| Know what a small diff could break outside itself | `/jstack:blast-radius` |
| Settle types and module shape before code | `/jstack:architect` |
| Get several attempts at one brief, merged into the best | `/jstack:arena` |
| Run parallel checks over slices, or race workers | `/jstack:swarm` |
| Have different models try to break a diff | `/jstack:interrogate` |
| Fix a bug test-first | `/jstack:tdd` |
| Apply TypeScript rules | `/jstack:typescript-best-practices` |
| Strip comments before review | `/jstack:no-comments` |
| Clean AI tells out of prose | `/jstack:unslop` |
| Write docs, a README, a PR description, or a commit message to a standard | `/jstack:technical-writing` |
| Hear the last reply again in plain words | `/jstack:bro` |
| Give agents a scripted way to drive the app | `/jstack:create-verification-skill` |
| Bring a verification skill back in line with the app | `/jstack:maintain-verification-skill` |
| Vet a performance number | `/jstack:benchmark-checklist` |
| Run a large change to review after stepping away | `/jstack:figure-it-out` |
| Keep a decision log during a run | `/jstack:show-me-your-work` |
| Check the CLIs and set the model per role | `/jstack:setup` |
| Turn what a finished task taught into skill edits | `/jstack:reflect` |
| Stop agents from repeating the same mistakes in a repo | `/jstack:correct` |
| Turn working habits into a mode skill | `/jstack:automate-me` |

Close calls:

- `how` explains what the code does. `why` explains the reasons. `teach` runs one or both and explains the result plainly.
- `arena` gives every worker the same brief and merges the best parts. `swarm` splits work into slices or a race and returns one report.
- A review inside `/jstack:go` runs the user's `code-review` skill and `interrogate` together and returns one table. `interrogate` alone runs only the adversaries.
- `recall` rebuilds context across recent chats. `ketchup` covers only this chat.

## Playbooks and principles

Playbooks are step lists inside `/jstack:go`, with no slash command. Describing the task picks one. These phrases name one directly:

- "babysit this pr" or "check on pr 123" runs Babysit. It stops at merge-ready.
- "land the stack" runs Shipping.
- "take over this branch" runs Session pickup.
- "pause safely" runs Pause safely.
- "full autopilot on this queue" runs Autopilot-full. "autopilot, don't merge" runs Autopilot-stack.
- "faz um plano" runs Multi-phase plan, which writes the plan and doesn't implement it.

The Playbooks section of [`go`](../go/SKILL.md) lists every playbook. Principles are one-rule skills that `/jstack:go` reads and names in the last line of its replies. The user steers with their names, as in "aplica o prove it works". The Principles section of [`go`](../go/SKILL.md) indexes all of them.

## Cost

jstack spends extra tokens on subagents and on the review panels (three seats, one of them the Codex CLI). To spend less, rerun `/jstack:setup` and lower a role's effort, or shorten a panel list.
