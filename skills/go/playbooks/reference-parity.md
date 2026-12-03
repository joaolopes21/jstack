### Reference parity

**The named app is the spec. You own matching it, not improving on it.**

Runs when the user asks to match another app or version, in any language: "same as", "like in", "igual ao", "como no".

1. Resolve the name to a repo with the repo names in `~/.claude/rules/jstack-local.md`, which also says where repos live. When the file or the name is missing, ask the user which repo it is. Run `git fetch` before you read one, and clone it from the forge when it is missing.
2. Read the reference's code for the part the user named, and run it when the part is visible or generated (a screen, a file, an email). A summary of the reference is not the spec.
3. Before you edit, show a table with three columns: the reference, the current repo, the change. Fill it with concrete values: font sizes, colors, tokens, components, the mechanism, the file layout.
4. Make the current repo match. "Same as" ("igual") and "exactly the same" make every difference a defect, including one where the current version looks better. Fix it, then name that case in one line.
5. Verify on the same surface. For UI, screenshot both apps at the same viewport. For a generated file, compare the two outputs cell by cell or byte by byte with a script, and show the script's result.

**Reply:** the table, what changed, the comparison result, and each difference you kept with the user's reason for it.
