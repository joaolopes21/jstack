# Codex seat

A role value that starts with `codex`, such as `codex gpt-6.2-sol high`, runs on OpenAI's model through the Codex CLI. The `Agent` tool cannot run that model, so a Claude subagent drives the CLI and relays the answer.

## Spawn

Spawn the seat as an `Agent` with `subagent_type: "general-purpose"`, `model: "haiku"`, and `effort: "low"`. Its only job is to run Codex and return the output. Give it this brief, with the placeholders filled:

> Run this command once and wait for it to finish. Do not do the task yourself.
>
> `codex exec -m <model> -c model_reasoning_effort=<effort> -s <sandbox> -C <dir> --skip-git-repo-check --ephemeral -o <out-file> "$(cat <brief-file>)"`
>
> When it exits, reply with the full contents of `<out-file>`, unchanged, and the exit code. If it fails, reply with the last 30 lines of its output and the exit code.

- `<model>` and `<effort>` come from the role value.
- `<sandbox>` is `read-only` for a judge or a reviewer that only reads, and `workspace-write` for a runner or an adversary that writes repros in its own worktree.
- `<dir>` is the seat's own worktree or output directory.
- `<brief-file>` holds the brief you would give a Claude seat, written to a file first so quoting stays intact.

## Fallback

When Codex rejects the model, retry once with `gpt-6.1-sol` at the same effort, and say so in your reply. When Codex itself fails (not installed, not logged in), drop the seat, keep at least two seats, and name the dropped seat in the reply.
