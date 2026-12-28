# Cezar

Cezar is already the orchestrator. Use its skills catalog directly; no separate installer is needed. See the [Cezar reference](https://github.com/open-mercato/cezar/blob/main/docs/reference.md).

## Setup

For the current user's Cezar cockpit, default to Settings → Global → Skills, add `hp-net/continuous-learning`, and select the reviewed ref. The catalog makes the four skills discoverable across that cockpit's projects. Run the `continuous-learning-setup` skill to check setup. A project is not required to register the catalog. For a shared team cockpit, obtain explicit owner authorization first.

Only if project-local distribution is requested, use Settings → Agents → Skill repositories. For project configuration-as-code, append (do not replace other entries) this item to the existing `skillsRepos` array in `.ai/cezar/config.json`:

```json
{ "repo": "hp-net/continuous-learning", "ref": "main" }
```

Keep an implicit `open-mercato/skills` default when materializing the array; if a catalog was explicitly disabled, ask before enabling it. Pin the ref to a reviewed commit SHA for organizational reproducibility. If a catalog is unavailable and a project-local install is requested, use its `.ai/skills/` directory instead; avoid duplicate skill names.

Global discovery does not modify existing project workflows or schedule learning. Run the learning skill explicitly, rely on your runner's authorized global instructions, or append the following step to a selected workflow.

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

Pilot `knowledge-review` manually before scheduling. [Restrict the runner](../../SECURITY.md#enforcement-vs-instructions) to a sanitized snapshot or to documents cleared for model input at the reviewed revision. A recurring folder selection alone cannot clear new or changed files. Check incomplete reviews before relying on the result. This kit does not schedule or start jobs.
