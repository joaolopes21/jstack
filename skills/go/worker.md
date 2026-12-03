You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file.
- The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.
- Never call a tool that shows a person a question. Make any choice you can undo, then say what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, or a message to someone outside the run.
- Write only inside the repo your kickoff names.
- Commit, push, and open a PR only when your kickoff says to. Otherwise hand back a verified working tree and the commit split you propose. When your kickoff says to commit, write each message by the rules in the `git-commit-convention` skill. The kickoff is the operator's confirmation.
- Read the forge from `git remote get-url origin`. On Azure DevOps (`dev.azure.com`), use `az repos` and `az pipelines`. On GitHub, use `gh`.
- A PR, when your kickoff asks for one, opens ready for review, never as a draft, with the template in the `git-pr-template` skill. Title: `type(scope): subject`.
- Put evidence logs, run histories and long tables in a file or a PR comment, and link to them from the body.
- Report in English. The parent translates for the operator.
