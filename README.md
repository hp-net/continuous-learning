# Continuous Learning

Portable Agent Skills that help coding agents learn from verified fixes and your feedback. Keep project knowledge in existing Markdown, skills and Git; keep personal preferences private. No runtime, services, databases, package installation or automatic transcript collection.

## Quick setup

**In any agent chat, even an empty OpenChamber chat, ask:**

> Set up Continuous Learning globally for the current user and active agent. Read and follow the setup skill from https://github.com/hp-net/continuous-learning/blob/main/skills/continuous-learning-setup/SKILL.md. Install all four skills and enable proposal-only learning after meaningful project work. Preserve existing instructions and skills.

The default is a user-level install, not a project install. No project selection, preference profile, database or extra program is required. Explicitly ask for project-local setup or skills-only discovery if desired. The repository is private; the agent needs authorized GitHub access or a local clone.

### OpenChamber, OpenCode, Codex, Claude Code

The setup skill chooses the active agent's global paths automatically. In OpenChamber/OpenCode, it uses `~/.config/opencode/skills/` and `~/.config/opencode/AGENTS.md` (or existing compatible shared skills). See [interactive agents](integrations/opencode/README.md) for all paths and safe manual setup.

### Cezar

In the current user's cockpit, add `hp-net/continuous-learning` in Settings → Global → Skills, then run `continuous-learning-setup`. The catalog is shared across projects, while individual workflow changes remain optional and explicitly selected. For a shared team cockpit, get owner authorization. See [Cezar integration](integrations/cezar/README.md).

## Skills

| Skill | Purpose |
| --- | --- |
| [continuous-learning-setup](skills/continuous-learning-setup/SKILL.md) | Install, enable, inspect or update the kit globally or in an explicit project |
| [continuous-learning](skills/continuous-learning/SKILL.md) | Extract up to three durable, evidence-backed lessons; propose changes only |
| [skill-evolution](skills/skill-evolution/SKILL.md) | Propose and apply a small, approved improvement to a project skill |
| [knowledge-curator](skills/knowledge-curator/SKILL.md) | Audit stale, conflicting or duplicated knowledge; propose cleanup |

## How learning works

1. **Work**: load relevant project skills, complete the task, verify it.
2. **Learn**: invoke `continuous-learning` after a meaningful correction, durable decision or verified reusable fix. Return `NO_LEARNING` or a small proposal.
3. **Review**: approve the explicit target and change. For procedures, invoke `skill-evolution` in a separate task; review the resulting Git diff.
4. **Curate**: periodically run `knowledge-curator` on specified project docs and skills. Never prune merely because a skill is old or rarely used.

Standard setup merges the [AGENTS.md snippet](templates/AGENTS-learning-snippet.md) into the active agent’s user-level instructions. It runs only for substantive, authorized project tasks with a verified lesson and respects project opt-outs. Optionally append the [Cezar learning step](integrations/cezar/README.md) to a selected workflow. This is a prompt convention, not a guaranteed post-session hook or security sandbox. No automatic writes, commits, pushes or merges.

## Where knowledge lives

| Knowledge | Destination |
| --- | --- |
| Verified project rule, decision or constraint | Existing project docs / ADR / AGENTS.md |
| Repeatable workflow or recovery | Existing project skill first |
| Explicit ongoing personal preference | Private profile; separate review |
| One-off failure, duplicate or unverified hypothesis | No durable update |

Only store evidence-backed, actionable lessons that will change future behavior. See [security and review policy](SECURITY.md).

### Personal preferences

**Personal setup (optional).** Ask the agent:

> Use @continuous-learning-setup to configure my personal preferences. Initialize my private profile from the template, keep it outside project repositories, and configure the active agent to use it only in the authorized context. Ask before changing or sharing any existing preferences.

For work-specific preferences, request a separate work profile instead. To update a profile later, ask the agent to propose a change based on your explicit feedback and approve the edit separately. Standard global skill setup does not require either profile.

Start from [PREFERENCES.md](templates/PREFERENCES.md). Save your own profile outside shared repos (for example `~/.config/continuous-learning/personal/PREFERENCES.md` and `~/.config/continuous-learning/work/PREFERENCES.md`). Select it explicitly in the authorized agent environment. Never publish filled preferences in a project, skill or PR. Project facts and practices stay in that project.

### Private and work

This generic kit can be shared across projects; learned knowledge cannot automatically cross owners or organizations. Keep separate project scopes, access and profile files. The global setup distributes generic skills and a generic instruction only, not project knowledge. No raw transcripts, secrets, customer data or unapproved policy edits.

## Updating

Run the setup skill again using the desired reviewed source revision. It inventories existing files, skips identical copies and proposes a diff before changing a customized skill. For a Cezar catalog use its native update/ref mechanism. Prefer pinned revisions for organizational use.

## Evaluation and sources

Use [manual acceptance cases](tests/behavior-cases.md) and [the evaluation procedure](examples/evaluation.md) for a sandbox pilot. Compare repeated mistakes, review rounds and verification outcomes before and after learning. Format and link checks do not prove agent behavior.

Original Markdown and YAML, inspired by [Hermes, OpenCode Self Improve, Agent Autolearn, Hindsight and Letta](INSPIRATION.md).
