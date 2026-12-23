# Cezar

Cezar is already the orchestrator. Use its skills catalog directly; no separate installer is needed. See the [Cezar reference](https://github.com/open-mercato/cezar/blob/main/docs/reference.md).

## Setup

In the target project, go to Settings → Agents → Skill repositories, add `hp-net/continuous-learning`, and select the reviewed ref. Then run the `continuous-learning-setup` skill. This makes the four skills discoverable; do not opt unrelated projects into learning.

For organization-wide discovery use Settings → Global → Skills only with explicit authorization. For configuration-as-code, append (do not replace other entries) the following item to the existing `skillsRepos` array in `.ai/cezar/config.json`:

```json
{ "repo": "hp-net/continuous-learning", "ref": "main" }
```

Keep an implicit `open-mercato/skills` default when materializing the array; if the catalog was explicitly disabled, ask before enabling it. Pin the ref to a reviewed commit SHA for organizational reproducibility. If the catalog is unavailable, install the four directories under the target project's `.ai/skills/` instead; avoid duplicate skill names.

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
