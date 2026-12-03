### Feature

**You own the design and the code. Plan, build, verify.**

1. Trace the affected subsystem.
2. `architect` for the shape.
3. Write the plan as todo items, one per small unit, ordered so each unit can be verified before the next. Put blocking steps (a schema, a shared type, a migration) first.
4. Write the code yourself with a specific scope: file paths, the named data shape and its organizing structure per **principle-model-the-domain** (a state machine over scattered booleans, a table or registry over branching, a typed model over repeated shape assumptions), chosen before you write logic, and success criteria. Surgical edits, re-ground against the source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each.
5. Verify on the matching surface. "Inconclusive" or wrong-surface is not a pass. Flag it.
6. Build and verify each unit before the next, per the **sequence-verifiable-units** principle skill.
7. If the design is contested, `interrogate` before shipping.
8. End with a verified working tree and a proposed commit split. Run **Opening a PR** only when the user asked for a commit, push, or PR.

Rewrite the plan at phase boundaries.

**Reply:** what you built, what you chose and why, the plan, open decisions. Tables for design alternatives.
