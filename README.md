# Continuous Learning

Portable Agent Skills that help coding agents learn from verified fixes and your feedback. Keep project knowledge in existing Markdown, skills and Git; keep personal preferences private. The kit is Markdown and YAML. It needs no runtime and collects no transcripts.

## Quick setup

### OpenCode, OpenChamber and Codex

For a fresh shared install, use the [skills.sh CLI](https://skills.sh/docs/cli). Check the [migration guide](integrations/opencode/README.md) first if you already have local copies.

```sh
npx skills add hp-net/continuous-learning -g -a opencode codex --skill '*'
```

This installs four skills for discovery in `~/.agents/skills/`. In a new session on each host where you want proposal-only learning, ask the agent to configure it.

> Use continuous-learning-setup to enable proposal-only learning for this user on the current host. Keep existing instructions and verify the installation.

OpenChamber uses OpenCode. An empty chat is fine. For Claude Code, isolated hosts, pinned revisions or setup without Node, follow the [manual paths](integrations/opencode/README.md) using the [setup skill](skills/continuous-learning-setup/SKILL.md) from an authorized checkout. Project-local setup and a private interview are separate requests.

### Cezar

In the current user's cockpit, add `hp-net/continuous-learning` in Settings → Global → Skills, then run `continuous-learning-setup`. The catalog is shared across projects, while individual workflow changes remain optional and explicitly selected. For a shared team cockpit, get owner authorization. See [Cezar integration](integrations/cezar/README.md).

## Skills

| Skill | Purpose |
| --- | --- |
| [continuous-learning-setup](skills/continuous-learning-setup/SKILL.md) | Install, inspect or update the kit. Separately, guide a private preference interview or review on request |
| [continuous-learning](skills/continuous-learning/SKILL.md) | Propose up to three lessons or check an applied project rule on request |
| [skill-evolution](skills/skill-evolution/SKILL.md) | Propose and apply a small, approved improvement to a project skill |
| [knowledge-curator](skills/knowledge-curator/SKILL.md) | Audit stale, conflicting or duplicated knowledge; propose cleanup |

## How learning works

1. **Work**: load relevant project skills, complete the task, verify it.
2. **Learn**: invoke `continuous-learning` after a meaningful correction, durable decision or verified reusable fix. Return `NO_LEARNING` or a small proposal.
3. **Review**: approve the explicit target and change. For procedures, invoke `skill-evolution` in a separate task; review the resulting Git diff.
4. **Check the outcome.** On request, compare first attempts on similar tasks before and after the change. See the [worked example](examples/evaluation.md).
5. **Curate**: periodically run `knowledge-curator` on specified project docs and skills. Never prune merely because a skill is old or rarely used.

Standard setup links or merges the [bundled instruction](skills/continuous-learning-setup/references/AGENTS-learning-snippet.md) into the active agent’s user-level instructions. It applies to substantive, authorized project tasks and respects opt-outs. An explicit standing preference can trigger a private review flag even when there is no project lesson. Optionally append the [Cezar learning step](integrations/cezar/README.md) to a selected workflow. These instructions rely on the agent following them. No automatic writes, commits, pushes or merges.

## Where knowledge lives

| Knowledge | Destination |
| --- | --- |
| Verified project rule, decision or constraint | Existing project docs / ADR / AGENTS.md |
| Repeatable workflow or recovery | Existing project skill first |
| Explicit ongoing personal preference | Private profile; separate review |
| One-off failure, duplicate or unverified hypothesis | No durable update |

Only store evidence-backed, actionable lessons that will change future behavior. See [security and review policy](SECURITY.md).

### Personal preferences

The [profile template](templates/PREFERENCES.md) starts empty. In a private chat, choose one file outside repositories. For example, ask the agent to start an interview in your own language.

> Use @continuous-learning-setup to initialize my personal profile at `~/.config/continuous-learning/personal/PREFERENCES.md`. Interview me briefly about how I want to work. Show me the proposed changes before saving any answers.

The optional [interview](skills/continuous-learning-setup/references/preferences.md) asks up to five questions, one at a time. Each answer guides the next question. Skip a topic or stop at any point. Review up to three changes at once and approve the exact file and diff in a separate turn. You can also ask to correct or forget one preference without repeating setup.

During a private project task, if you correct the same aspect of the agent's working style on two different items, the agent may ask once whether to carry that choice forward. It uses only this task, with no background tracking or profile lookup. Say “skip memory suggestions” to opt out. Shared or unattended runs never ask and may report only a generic flag for an explicit standing choice.

### What does the agent remember?

> In this private chat, use @continuous-learning-setup to show what you remember about me from my whole personal profile at `~/.config/continuous-learning/personal/PREFERENCES.md`. Include the source and date of each confirmed choice. Leave the file unchanged.

The inventory separates confirmed choices, [old template examples](skills/continuous-learning-setup/references/legacy.md) and unverified entries. Each confirmed bullet ends with a marker such as `[source=interview confirmed=2025-03-12]`. The source describes how you chose the rule and the date records when you affirmed it for future tasks. No chat history is stored in the profile. You can limit the inventory to a named section.

### Using and reviewing a profile

For work, select a separate file such as `~/.config/continuous-learning/work/PREFERENCES.md`. Select the file per private task or in trusted user instructions specific to that environment. For example, “Compare these drafts using my communication preferences in `~/.config/continuous-learning/work/PREFERENCES.md`.” Generic questions skip the profile. Your current request takes precedence.

Load the [user instruction](skills/continuous-learning-setup/references/AGENTS-learning-snippet.md) before providing a profile path. It limits ordinary personalization to one topic in one section, up to three complete bullets and 600 characters per task. If the agent cannot filter before returning text or the selection exceeds either limit, it skips personalization. This limit does not cap total model tokens or restrict mandatory project instructions.

Instructions alone cannot enforce file access. [Test the reader with synthetic data](examples/evaluation.md) before selecting a real file. For sensitive profiles, use a reader restricted to the intended excerpt or provide only that excerpt in private.

For occasional maintenance, ask in private whenever useful. Reviews never run on a schedule.

> Use @continuous-learning-setup to audit only the Communication section of my personal profile at `~/.config/continuous-learning/personal/PREFERENCES.md`. Flag duplicate, conflicting or outdated choices. Leave the file unchanged.

An audit covers only the requested section or explicitly selected whole profile. It returns up to three findings. Ask for a separate cleanup diff if needed. Old entries can still be valid.

### Moving from Personal Memory

You can keep selected preferences without installing the old helper. In a private session, name the specific approved Markdown records and **one** matching destination profile. Ask `continuous-learning-setup` to preview the transfer. Review the context and exceptions, approve the diff separately, then try a relevant task using just the new profile. Leave project knowledge in its project.

The kit leaves original records, installed skills and routing instructions untouched. For a trial, select only the new profile. Try a routine personalized task, an explicit exception and a generic question. Check which files and sections actually reached the agent. If the trial fails, stop selecting the new profile and resume the previous workflow.

Before retiring Personal Memory, verify the trial in your daily environment, preserve the original records separately from the software archive and review any remaining references to the old helper. The Markdown workflow relies on agent instructions and human review. It provides no file locking, hash checks, backup management or automatic uninstall.

### Private and work

This generic kit can be shared across projects; learned knowledge cannot automatically cross owners or organizations. Keep separate project scopes, access and profile files. The global setup distributes generic skills and a generic instruction only, not project knowledge. No raw transcripts, secrets, customer data or unapproved policy edits.

## Updating

For the shared install, check just this source. Review incoming changes, including the OpenCode instruction, and resolve any local edits before running the second command.

```sh
npx skills check -g --source hp-net/continuous-learning
npx skills update -g --source hp-net/continuous-learning
```

These commands track the default branch (`main`). OpenCode can load the bundled file directly. Review copied instructions separately after upgrades. For manual installs, rerun setup from the desired revision. Cezar uses its own catalog and ref. Prefer reviewed commit pins for organizational use.

Upgrades leave profiles untouched. Ordinary personalization skips **all unmarked entries**, including custom choices from earlier versions. Ask for a private inventory, select the choices you still want and review the proposed markers before approving the edit. The agent never confirms old entries in bulk.

## Releasing a version

The [Skills release workflow](.github/workflows/skills-release.yml) validates pull requests and pushes to `main`. Publishing a numbered release is a separate maintainer action.

1. Review the diff, run relevant [acceptance cases](tests/behavior-cases.md) and record any pending host checks. Review any approval boundary changes explicitly.
2. In GitHub Actions, choose **Skills release → Run workflow**, select `main` and enter an unused version such as `v1.2.3`. The workflow validates the selected commit and creates a Git tag and GitHub Release at that commit.
3. Verify access with `npx skills add hp-net/continuous-learning --list` and check a managed installation as above. For exact reproduction use the release commit in a manual checkout or Cezar's ref.

[skills.sh discovers skills from GitHub](https://skills.sh/docs/faq). A push to `main` makes changes available to CLI users, even before a release. Tags mark reviewed snapshots. The public directory uses anonymous installation telemetry. There is no separate upload or guaranteed listing time. The workflow checks discovery without generating installation counts.

## Evaluation and sources

Use [manual acceptance cases](tests/behavior-cases.md) and [the evaluation procedure](examples/evaluation.md) for a sandbox pilot. Compare repeated mistakes, review rounds and verification outcomes before and after learning. Format and link checks do not prove agent behavior.

Original Markdown and YAML, inspired by [Hermes, OpenCode Self Improve, Agent Autolearn, Hindsight and Letta](INSPIRATION.md).
