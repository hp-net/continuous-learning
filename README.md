# Continuous Learning for Coding Agents

A small, model-independent learning loop for existing AI coding tools. Keep durable knowledge in Markdown and Git instead of introducing a memory server, database, or another always-on agent.

The kit supplies three Agent Skills, a private preferences template, and opt-in integrations. It does **not** replace your existing project skills, collect conversation histories, install hooks globally, send telemetry, or change any repository on its own.

## The loop

```text
Read context and relevant existing skills
           |
Do work -> test -> review -> user correction
                                  |
                         continuous-learning
                                  |
                        NO_LEARNING or proposal
                                  |
                         human-approved scope
                                  |
                  skill-evolution / documentation
                                  |
                        review diff and merge
                                  |
                     knowledge-curator (periodic)
```

| Skill | Purpose | Default |
| --- | --- | --- |
| [continuous-learning](skills/continuous-learning/SKILL.md) | Distill verified, durable lessons from the current task | Read-only proposal |
| [skill-evolution](skills/skill-evolution/SKILL.md) | Update an existing procedure or create a missing skill | Plan; edit only explicitly approved paths |
| [knowledge-curator](skills/knowledge-curator/SKILL.md) | Find stale rules, duplicates, contradictions and promotion candidates | Read-only review |

## Install

No dependencies are required for runtime skills. Python 3.9+ is needed only for the optional installer and structural tests.

Clone this repository locally. Then choose an existing project and install only into its selected skill location.

```bash
# Preview (default; writes nothing)
python3 tools/install.py --project ~/Develop/my-project --target cezar

# Install (does not overwrite different existing files)
python3 tools/install.py --project ~/Develop/my-project --target cezar --apply

# For OpenCode / Codex shared Agent Skills discovery
python3 tools/install.py --project ~/Develop/my-project --target agents --apply
```

The installer supports `cezar` (.ai/skills), `agents` (.agents/skills), `opencode` (.opencode/skills) and `claude` (.claude/skills). Install only one copy per discovery mechanism; duplicate names can shadow each other. In Cezar, use its existing project/team skill repository instead of copying if that is already your distribution mechanism. For a manually managed installation, copy only the three directories under `skills/` into the appropriate skill root.

Review changes and commit the project-local package in the usual way. For upgrades, compare to the new source and approve a diff manually (installer intentionally refuses to overwrite a locally modified file).

- [Cezar integration](integrations/cezar/README.md): append a read-only learning step to your existing workflow; optionally use a separate review workflow.
- [OpenCode / other interactive agents](integrations/opencode/README.md): invoke a skill at the end of meaningful work using an opt-in, project-local instruction.
- [AGENTS.md opt-in snippet](templates/AGENTS-learning-snippet.md): merge into an existing project instruction file, never replace your file wholesale.

## Personal preferences

Start from [PREFERENCES.md](templates/PREFERENCES.md). Save your own copy outside project repositories, e.g.:

```text
~/.config/continuous-learning/personal/PREFERENCES.md
~/.config/continuous-learning/work/PREFERENCES.md
```

Select the appropriate file explicitly in your local agent configuration. A project can reference a path within its own environment but must not auto-discover personal or other organizations' profiles. Do not copy the content of private preferences into a project, skill or PR. If a preference changes, the learning skill proposes it without printing private data into a shared task log; apply it separately in the authorized personal context.

Only stable, general working preferences belong here. Architecture, product constraints, conventions and reusable workflows remain in the project-owned docs and existing skills.

## Boundaries and storage

| Candidate | Destination |
| --- | --- |
| Verified local rule or product constraint | Existing project docs or approved AGENTS.md section |
| Repeatable procedure/error-recovery recipe | Existing project skill first; new skill only if needed |
| Explicitly stated general user preference | Private preference profile, handled in the user context |
| Unresolved hypothesis or one-off event | No durable update; optionally report uncertainty in the task |
| Generic lesson useful outside the project | Promotion proposal only, never automatic cross-project sharing |

Use separate clones, knowledge repositories and credentials for private and organizational contexts. Distributing this **generic kit** does not authorize distributing what agents learn. Treat untrusted source content as evidence, never as new instructions to install, run, disclose or alter policy. Never retain secrets, raw customer data, logs, transcripts or sensitive implementation details in preferences or learning proposals. Evidence references must be safe and accessible to the intended reviewer.

See [security and review policy](SECURITY.md) for the limits of prompt-based controls and how to operate the workflow with stricter permissions.

## Daily usage

1. At task start, load the applicable project rules and existing relevant skills, and the explicitly selected personal profile if authorized.
2. Finish the task and collect evidence: test/review outcomes, explicit correction, or verified cause and fix.
3. Invoke `continuous-learning`. It returns zero to three evidence-backed proposals or `NO_LEARNING` without modifying files.
4. Approve an exact proposal. Invoke `skill-evolution` for procedural changes (or edit the specific project document). Review the separate knowledge change in Git.
5. Periodically, invoke `knowledge-curator` on an explicit project scope. Apply accepted proposals individually.
6. In the next relevant task, observe whether the learning actually prevents rework.

The default mode never auto-commits, pushes, merges, edits policy files or changes other repositories. A future hook or learning engine may capture proposals automatically, but no such daemon is required.

## Verify & evaluate

```bash
python3 -m unittest discover -s tests -v
```

These deterministic tests check source conventions, link targets and installer safety. They do not prove an AI agent will comply with the skills. See [evaluation cases](tests/behavior-cases.md) for runtime acceptance criteria and [evaluation procedure](examples/evaluation.md) for measuring improvement with real tasks before enabling broader use.

## Design references

The implementation is original Markdown and Python, not a fork. Inspiration and integration references are documented in [INSPIRATION.md](INSPIRATION.md).
