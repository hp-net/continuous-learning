# Continuous Learning

Portable Agent Skills that help coding agents learn from verified fixes and your feedback. Keep project knowledge in existing Markdown, skills and Git; keep personal preferences private. No runtime, services, databases, package installation or automatic transcript collection.

## Quick setup

**In any existing project, ask your agent:**

> Set up Continuous Learning in this project. Read and follow the setup skill from https://github.com/hp-net/continuous-learning/blob/main/skills/continuous-learning-setup/SKILL.md. Preserve existing skills and workflow, use project-local configuration, enable proposal-only learning after meaningful work, and show me the changes.

The repository is private; the agent needs authorized GitHub access or a local clone. If it cannot read the link, provide the checkout path. Nothing needs to be executed from this repository.

### Cezar

Add `hp-net/continuous-learning` to the project's existing skill repositories in Settings → Agents → Skill repositories. Then run the `continuous-learning-setup` skill. Use Settings → Global → Skills only if you explicitly want every project to discover the generic kit; discovering skills does not opt projects into learning. See [Cezar integration](integrations/cezar/README.md).

### OpenChamber, OpenCode, Codex, Claude Code

Use the setup prompt above. The agent copies the four `skills/<name>/` directories, including references, into the appropriate existing project skill root. For manual setup, copy them into the project's `.agents/skills/` (OpenCode/Codex), `.opencode/skills/` (OpenCode-specific) or `.claude/skills/` (Claude Code). Do not overwrite existing skills or install duplicate copies. See [interactive agents](integrations/opencode/README.md).

## Skills

| Skill | Purpose |
| --- | --- |
| [continuous-learning-setup](skills/continuous-learning-setup/SKILL.md) | Install, opt in, inspect or update the kit in an existing project |
| [continuous-learning](skills/continuous-learning/SKILL.md) | Extract up to three durable, evidence-backed lessons; propose changes only |
| [skill-evolution](skills/skill-evolution/SKILL.md) | Propose and apply a small, approved improvement to a project skill |
| [knowledge-curator](skills/knowledge-curator/SKILL.md) | Audit stale, conflicting or duplicated knowledge; propose cleanup |

## How learning works

1. **Work**: load relevant project skills, complete the task, verify it.
2. **Learn**: invoke `continuous-learning` after a meaningful correction, durable decision or verified reusable fix. Return `NO_LEARNING` or a small proposal.
3. **Review**: approve the explicit target and change. For procedures, invoke `skill-evolution` in a separate task; review the resulting Git diff.
4. **Curate**: periodically run `knowledge-curator` on specified project docs and skills. Never prune merely because a skill is old or rarely used.

For opt-in automatic prompting, merge the [AGENTS.md snippet](templates/AGENTS-learning-snippet.md) into your project instructions, or append the [Cezar learning step](integrations/cezar/README.md) to a workflow. This is a prompt convention, not a guaranteed post-session hook or security sandbox. No automatic writes, commits, pushes or merges.

## Where knowledge lives

| Knowledge | Destination |
| --- | --- |
| Verified project rule, decision or constraint | Existing project docs / ADR / AGENTS.md |
| Repeatable workflow or recovery | Existing project skill first |
| Explicit ongoing personal preference | Private profile; separate review |
| One-off failure, duplicate or unverified hypothesis | No durable update |

Only store evidence-backed, actionable lessons that will change future behavior. See [security and review policy](SECURITY.md).

### Personal preferences

Start from [PREFERENCES.md](templates/PREFERENCES.md). Save your own profile outside shared repos (for example `~/.config/continuous-learning/personal/PREFERENCES.md` and `~/.config/continuous-learning/work/PREFERENCES.md`). Select it explicitly in the authorized agent environment. Never publish filled preferences in a project, skill or PR. Project facts and practices stay in that project.

### Private and work

This generic kit can be shared across projects; learned knowledge cannot automatically cross owners or organizations. Keep separate project scopes, access and profile files. No raw transcripts, secrets, customer data or unapproved policy edits.

## Updating

Run the setup skill again using the desired reviewed source revision. It inventories existing files, skips identical copies and proposes a diff before changing a customized skill. For a Cezar catalog use its native update/ref mechanism. Prefer pinned revisions for organizational use.

## Evaluation and sources

Use [manual acceptance cases](tests/behavior-cases.md) and [the evaluation procedure](examples/evaluation.md) for a sandbox pilot. Compare repeated mistakes, review rounds and verification outcomes before and after learning. Format and link checks do not prove agent behavior.

Original Markdown and YAML, inspired by [Hermes, OpenCode Self Improve, Agent Autolearn, Hindsight and Letta](INSPIRATION.md).
