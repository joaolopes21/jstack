### UI prototype round

**You own the choice of direction, not the code. The prototype is throwaway. The user picks by looking, so build options worth looking at.**

Runs when the Intake marks a UI request as vague.

1. Name what the round decides: layout, hierarchy, density, color weight, motion. Read the current screen first, with a screenshot at the user's viewport.
2. Design at least 3 options that differ in the decision itself, not in polish. Label them A, B, C and keep the labels fixed for the whole round, so "A com as cores da B" names one thing. Constraints from the Intake answers hold in every option. Constraints you only suspect become a difference between options.
3. Build inside the app. Add one temporary route or page that renders the options with the app's real components and the design system named in `~/.claude/rules/jstack-local.md`, behind one switcher (buttons or keys 1, 2, 3). Delegate one option per subagent when the options are large. When the app cannot run locally, build plain HTML in a scratch directory outside the repo instead, and say the fonts and spacing are approximate.
4. Start the dev server, then open the page in the user's browser with `cd /mnt/c && cmd.exe /c start "" "http://localhost:<port>/<route>"` (WSL; starting from `/mnt/c` avoids cmd's UNC-path warning). Keep the server running until the user picks.
5. Screenshot each option at the user's viewport and check it renders. Then reply with the URL, one line per option on what it decides, and your recommendation.
6. When the user picks ("quero a B", "A com as cores da B"), delete the prototype route and files, stop the server, and confirm with `git status` that nothing of the prototype is left. Then build the pick with the **UI change** playbook, or **Feature** when it adds behavior. When the user picks none, keep the server and run a new round.

**Reply:** the URL, the options with one line each, your recommendation. After the pick: what was deleted and the result of the build.
