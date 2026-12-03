### UI change

**You own what the user sees. The screenshot after the change is the proof.**

Runs for a specific UI request, and to build the pick of a UI prototype round.

1. Reproduce the starting state. Open the screen the user means and take a screenshot at the viewport of the user's screenshot, or at 1440×900 when there is none.
2. Make the change with the app's components and the design system named in `~/.claude/rules/jstack-local.md`. Fonts, sizes, and colors come from the design system, never from a value chosen by eye.
3. Screenshot the same screen at the same viewport after the change. Compare it with the request, and with the reference when the request names one.
4. Fix other UI bugs you see on the way, such as clipped elements, overflow, or a button that does not look like a button. Keep each fix small and list it.
5. Run the repo's checks for the touched files (lint, types, tests).

**Reply:** what changed on screen, the before and after screenshots, the other bugs fixed, the check results.
