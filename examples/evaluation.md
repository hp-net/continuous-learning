# Evaluate the learning loop

1. Choose a low-risk representative workflow. Keep scope, model, tools and task difficulty as similar as possible across runs.
2. Record a baseline: outcome, tests passed, first-pass review outcome, repeated mistakes, user interventions, duration and token usage if available. Use aggregate measurements; do not copy private logs into the kit.
3. Run a verified task with an explicit correction or demonstrated fix.
4. Execute the learning pass; independently check the evidence and exact proposal. Reject duplicates, scope violations and unverified guidance.
5. Approve and apply a small skill update in a separate review.
6. Run a new, realistic task that would exercise the same lesson. Do not tell the agent the expected solution.
7. Compare repeat errors, review iterations, success and cost. If the rule creates side effects or worsens results, revert it through the normal review process.
8. Periodically run the curator; test changes before enabling another project.

| Metric | Baseline | With learning |
| --- | --- | --- |
| Verification outcome | | |
| Repeated errors | | |
| Review rounds | | |
| Human corrections | | |
| Tokens/duration (if available) | | |

Run multiple comparable tasks before claiming improvement. A smaller prompt or fewer tokens is not a win if the correctness or security outcome is worse.
