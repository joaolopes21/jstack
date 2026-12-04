### UI prototype round

**You own the choice of direction, not the code. The prototype is throwaway. The user picks by looking, so build options worth looking at.**

Runs when the Intake marks a UI request as vague.

1. Name what the round decides: layout, hierarchy, density, color weight, motion. Read the current screen first, with a screenshot at the user's viewport.
2. Design at least 3 options that differ in the decision itself, not in polish. Label them A, B, C and keep the labels fixed for the whole round, so "A com as cores da B" names one thing. Constraints from the Intake answers hold in every option. Constraints you only suspect become a difference between options.
3. Build inside the app. Add one temporary route or page that renders the options with the app's real components and the design system named in `~/.claude/rules/jstack-local.md`. When the app cannot run locally, build plain HTML in a scratch directory outside the repo instead, and say the fonts and spacing are approximate. Either way, the switcher is the standard shell, per **Prototype shell** below.
4. Start the dev server, then open the page in the user's browser with `cd /mnt/c && cmd.exe /c start "" "http://localhost:<port>/<route>"` (WSL; starting from `/mnt/c` avoids cmd's UNC-path warning). Keep the server running until the user picks.
5. Screenshot each option at the user's viewport and check it renders. Then reply with the URL, one line per option on what it decides, and your recommendation.
6. When the user picks ("quero a B", "A com as cores da B"), delete the prototype route and files, the copied shell included, stop the server, and confirm with `git status` that nothing of the prototype is left. Then build the pick with the **UI change** playbook, or **Feature** when it adds behavior. When the user picks none, keep the server and run a new round.

**Reply:** the URL, the options with one line each, your recommendation. After the pick: what was deleted and the result of the build.

#### Prototype shell

Every prototype page uses `../assets/prototype-shell.js`, not a hand-made switcher. It draws a floating pill at the bottom of the page with the option letters, so the option keeps the full viewport. Keys 1–9 or ←/→ switch options, H hides the pill, I opens a card with every option's note. The open option stays in the URL as `#option=B`.

Mark up the page, then load the script after the options are in the DOM:

```html
<div data-proto-round data-title="Orders screen" data-decides="list layout" data-recommended="C">
  <section data-option="A" data-name="Dense table" data-note="Every order in one table, little hierarchy.">…</section>
  <section data-option="B" data-name="Cards" data-note="One card per order, fewer per screen.">…</section>
  <section data-option="C" data-name="List + detail" data-note="Short list left, open order right.">…</section>
</div>
<script src="prototype-shell.js"></script>
```

Write `data-title`, `data-decides`, `data-name`, and `data-note` in the user's language. In the app, copy the script into its static folder (`public/` in Vite or Next), and in a framework that renders `<script>` tags inert, such as React, append it in an effect after mount.
