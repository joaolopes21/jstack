### Review

**You own one report the user can act on in a minute. Review only. Fix nothing until the user picks.**

1. Scope: what the user names. Otherwise the branch diff from its merge base with the base branch, through the working tree.
2. Run both reviews in parallel:
   - the `code-review` skill (Standards and Spec), on the scope;
   - the **interrogate** skill, on the same scope.
3. Merge the findings into one table. A finding both reviews found is one row. Order by severity.

   | # | Achado | Gravidade | Onde | Quem achou | Provado? |
   |---|---|---|---|---|---|
   | 1 | what breaks, in plain words | alta, média, baixa | `path:line` | code-review (Standards or Spec), interrogate (seats) | sim, with the command, or n/a |

4. Under the table, write one line: which rows are worth fixing before the merge, and why.
5. Stop. The user answers with the rows to fix ("corrija o 1 e o 3"). Each fix then runs through **Bug fix** or **Refactoring**.

**Reply:** the table and the recommendation line. Put the long evidence (commands, outputs) in a file and link it.
