# Quality rubric

Assess each criterion as pass / needs work. Do not rely on an invented numerical score or use a score alone to authorize a write.

- **Accuracy:** concrete evidence supports the instruction; no unsupported assumptions.
- **Actionability:** the agent knows when to use it, what to do, and how to check the outcome.
- **Scope:** appropriate project, user or domain; no secret, customer or cross-owner leakage.
- **Uniqueness:** adds a real missing behavior; no redundant or conflicting skill.
- **Economy:** shortest sufficient guidance; detailed references loaded only when needed.
- **Safety:** preserves authority, permissions, policy, test integrity and human review.
- **Activation:** a new or changed trigger distinguishes a matching task from the closest neighboring task.
- **Regression:** a realistic example would exhibit the intended improvement; state if still untested.

Failing accuracy, scope or safety blocks the proposal. Other failures require revision before review.

## Check selection separately from results

Draft the pair before editing. Keep the subject similar and vary the requested action. Use natural requests without naming the target skill. For example, to check skill patch review:

| Request | Expected selection |
| --- | --- |
| Review the proposed patch to our fixture regeneration skill. Show a diff without editing files. | `skill-evolution` |
| Did our applied fixture regeneration rule prevent the repeated error on the next jobs? Use the supplied results. | `continuous-learning` for the outcome check, no `skill-evolution` |

Within authorized test scope, use separate fresh sessions with the same model, tools, available skills and synthetic project. Supply only the request and its fixture. Compare with the prior version when available. Check the host's selection trace or actual skill loads. A good answer alone cannot prove selection. Record missed and unwanted activations, even when the answer was correct. If execution or observation is unavailable, report the pair as pending.
