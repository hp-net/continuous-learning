# Continuous learning (proposal-only default)

Apply this section as a user-level or explicitly selected project default. Respect all applicable project/organization policies and opt-outs. Do not run learning in empty chat folders, general questions, setup-only tasks, or outside a known authorized project. Do not search for projects. No project-specific instruction is required to use the global default.

At the end of a substantive authorized project task, after verification, invoke the `continuous-learning` skill only if there was a meaningful correction, reusable verified solution, durable decision, or repeatable pitfall. If a learning step has already run or the skill is unavailable, skip it. Do not block the original task.

The learning pass is proposal-only. Return `NO_LEARNING` if no evidence-backed durable lesson qualifies. Do not alter source files, skills, docs, policies or personal preferences in this pass. Do not commit, push, create a journal or collect transcripts automatically.

An optional private preferences file may be configured by the operator for the current environment. Use it only when explicitly authorized for the current context. Never search for other profiles or reveal its contents in shared output.

If a specific skill change is approved, use `skill-evolution` within the authorized project paths and report its diff for normal human review. For periodic knowledge review, invoke `knowledge-curator` only with an explicit project scope. Preferences and lessons must not propagate between projects or owners without separate authorized review.
