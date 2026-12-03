---
name: godeep
description: The go flow for large features that need an ADR. Grills the user with docs (ADR and glossary) before any code, waits for the go-ahead, then runs go. Type /jstack:godeep with a feature.
disable-model-invocation: true
---

# Go deep

Read [`../go/SKILL.md`](../go/SKILL.md) in full and follow it, with one change: this file replaces its Intake.

## Intake

1. **Grill with docs.** Run the `grilling` skill together with the `domain-modeling` skill, which is what the user's `grill-with-docs` skill does. Two changes to how `grilling` asks:
   - Ask through `AskUserQuestion`, at most 4 questions per call, one call per round. Put your recommendation first in each question's options and mark it recommended in the user's language (`(Recommended)`, `(Recomendado)`).
   - A question that needs a long explanation or code to compare carries it in each option's `preview` field.
2. **Write as decisions settle.** Follow `domain-modeling` for where files go: the ADR in `docs/adr/`, the glossary in `CONTEXT.md`, each created only when there is something to write. Write both in English. Terms the UI shows in another language stay in that language inside the English text.
3. **Stop when the frontier is empty.** Every branch of the design tree visited, nothing silently assumed.
4. **Hand back and wait.** Show a summary of every decision, the ADR and `CONTEXT.md` paths, and the playbook you will run (usually **Feature**, or **Multi-phase plan** for work that spans phases). Wait for the user's go-ahead in any words ("go ahead", "pode implementar"). Answers to the summary that change a decision go back to step 1.

After the go-ahead, continue with go's Non-negotiables and the matched playbook. The ADR is the spec. A decision that turns out wrong during the build goes back to the user, and the ADR changes before the code does.
