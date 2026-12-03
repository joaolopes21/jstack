### Opening a PR

Runs only when the user's message asks for a commit, a push, or a PR. Every other playbook ends at a verified working tree with a proposed commit split.

1. Work on a branch off trunk, and keep unrelated work out of it. Run the `deslop` skill over the diff.
2. Commit in small, landable units with messages from the `git-commit-convention` skill.
3. Push when the user asked for a push or a PR.
4. Open or update the PR with the `git-pr-template` skill, ready for review, never as a draft. On Azure DevOps it uses `az repos pr`. On GitHub, run `gh pr create` with the same template body.

Stack follow-ups by base branch. Opening a PR does not start a babysit.
