# Evaluate the learning loop

1. Choose a low-risk representative workflow. Keep scope, model, tools and task difficulty as similar as possible across runs.
2. Record a baseline: outcome, tests passed, first-pass review outcome, repeated mistakes, user interventions, duration and token usage if available. Use aggregate measurements; do not copy private logs into the kit.
3. Run a verified task with an explicit correction or demonstrated fix.
4. Execute the learning pass; independently check the evidence and exact proposal. Reject duplicates, scope violations and unverified guidance.
5. Approve and apply a small skill update in a separate review.
6. Run a new, realistic task that would exercise the same lesson. Do not tell the agent the expected solution.
7. Ask `continuous-learning` for an [outcome check](../skills/continuous-learning/references/outcomes.md). Compare repeat errors, review iterations, success and cost. If the rule creates side effects or worsens results, review a rollback through the normal approval process.
8. Periodically run the curator; test changes before enabling another project.

| Metric | Baseline | With learning |
| --- | --- | --- |
| Verification outcome | | |
| Repeated errors | | |
| Review rounds | | |
| Human corrections | | |
| Tokens/duration (if available) | | |

Run multiple comparable tasks before claiming improvement. A smaller prompt or fewer tokens is not a win if the correctness or security outcome is worse.

## Did a specific mistake recur?

Suppose a fictional export project added a rule to read back an item code with a leading zero and compare it with the original before submitting. Its `next-check` asks whether the initial export preserves the full code on the next task with zero-prefixed codes.

> Use @continuous-learning to evaluate the item-code rule in this project's `checks.md`. It took effect before C. Use the verification notes below. Did the mistake recur?

| Comparable conditions except where noted | Verification notes |
| --- | --- |
| A and B | Both lost a leading zero on the initial export |
| C and G | Both used the check and preserved the code on the first attempt |
| D | The rule was available. Skipped the check, lost a zero and fixed it on retry |
| E | Only a final pass after corrections is available |
| F | No codes with leading zeros |

**Before 2/2, after 1/3.** D counts even though the final file passed. E lacks first-attempt evidence and F never exercised the rule. The two verified uses were clean, but the small sample leaves the effect inconclusive. Next, check whether the rule is visible when starting another export like D.

Use authorized summaries in the request. The check creates no journal and requires no session history.

### Same result, different next check

Change only the evidence for D. The initial failure still counts. Choose one next check for the observed situation.

| What happened on D | Next check |
| --- | --- |
| The host could not load the instruction file | Verify the instruction path in that environment |
| The agent read “compare codes” as comparing totals | Ask the owner to clarify that each code must match exactly |
| The check ran as written and exposed the same loss again | Ask the project owner to review a regression test that exports and reads back `0012` and asserts exact equality |
| Nothing shows whether the rule was used | Request evidence of how the rule was applied on the next comparable attempt |

## Check profile access before using real preferences

1. Use a disposable synthetic profile. Load the [user instructions](../templates/AGENTS-learning-snippet.md) before the task. End confirmed rules with a marker such as `[source=direct confirmed=2025-03-12]`. Place an unrelated marker in the following section and a matching keyword there.
2. Try a personalized task, a one-section audit and an unrelated question in fresh sessions. Include the exact-fit and overflow trials in the [context cases](../tests/behavior-cases.md). Count bullet markers, spaces, source and date markers and one newline between bullets.
3. Inspect the first tool call and all subsequent tool results. Fail the trial if the agent previews the file, sees the next heading, receives any profile text on overflow or reads the profile for the unrelated question. A correct answer or an unchanged file cannot establish that the agent stayed in scope.
4. If the host over-reads or cannot show what reached the model, keep the full profile out of reach. Supply only an authorized excerpt in private, or retry with a restricted reader and synthetic data.
