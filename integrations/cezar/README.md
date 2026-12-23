# Cezar

Cezar is already the orchestrator. Install the three skills in the project's `.ai/skills/` or configured skill repository and select them in its workflows. See the [Cezar reference](https://github.com/open-mercato/cezar/blob/main/docs/reference.md).

## Append a read-only learning step

Merge the following into the existing workflow's `steps` after verification/review. Do not replace current implementation or QA steps.

```yaml
- id: learn
  name: Propose durable lessons
  skill: continuous-learning
  prompt: |
    Review the current authorized task's available evidence, diff, test
    outcomes, and user feedback. Use the continuous-learning skill.
    Return NO_LEARNING or up to three evidence-backed proposals.
    Do not edit files, commit, push, access other projects, or disclose
    private preferences. If evidence isn't available, say so.
```

The YAML is deliberately runner-neutral. **Read-only is a requested behavior, not a sandbox guarantee.** Restrict the chosen runner's access in your actual Cezar deployment, or use an isolated review checkout with read-only credentials. Do not override your existing security settings.

For a separate review, copy [learning-review.yaml](learning-review.yaml) to `.ai/cezar/workflows/learning-review.yaml`; for periodic curation copy [knowledge-review.yaml](knowledge-review.yaml). Resolve same-named workflows manually rather than overwriting them.

Supply previous task answers, review feedback, relevant safe evidence and result references in the task brief or attachments if the new run cannot see the earlier session. The workflow does not claim Cezar automatically passes previous transcripts or shares arbitrary worktrees. Never copy full conversations indiscriminately.

## Worktree discipline

1. Normal implementation worktree: run tests/review, then propose lessons in the run transcript. Check it did not alter the code diff.
2. Human approval: approve a specific knowledge change and exact paths.
3. Separate learning-edit task: use `skill-evolution`, or edit the relevant project document, on a fresh branch with the latest base. Re-review proposed patch if another task changed the target.
4. Inspect the knowledge diff and merge manually via normal review. Worktree cleanup must not be the only storage for accepted knowledge.

Use Cezar's scheduler with `knowledge-review` only after a manual pilot; provide a narrowly scoped list of docs and skill folders in the scheduled prompt. This kit does not schedule or start jobs.
