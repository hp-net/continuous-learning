# Continuous Learning

[![Browse all four skills on skills.sh](https://img.shields.io/badge/skills.sh-4_skills-171717)](https://skills.sh/hp-net/continuous-learning)

Turn a fix you’ve verified into an instruction your coding agent can follow next time. The agent proposes what to change, where it belongs and what evidence supports it. **You decide what gets saved.**

## Quick setup

Install all four skills for **Codex and OpenCode** with Node.js and the [skills CLI](https://skills.sh/docs/cli). OpenChamber uses OpenCode. If you already copied the skills manually, [check the migration guide](integrations/opencode/README.md#migrate-existing-copies) first.

```sh
npx skills add hp-net/continuous-learning -g -a opencode codex --skill '*'
```

The agents share one copy in `~/.agents/skills/`. If you only use one agent, keep just its name after `-a`. Start a new session to use the skills on demand.

- **Claude Code or no Node.js?** Follow the [manual setup guide](integrations/opencode/README.md#manual-paths).
- **Cezar?** Add `hp-net/continuous-learning` under **Settings → Global → Skills** in your own cockpit. [Choose a workflow](integrations/cezar/README.md) if you want it to suggest lessons.

## Try it after a fix

Once you’ve verified a fix, try this prompt in the same conversation.

> Use continuous-learning to review the fix we just tested. What should we do differently next time? Leave all files unchanged.

Suppose a schema change broke the integration tests. Here’s an excerpt from a proposal you might see.

```text
destination: docs/testing.md
evidence: Tests passed after regenerating fixtures.
change: Regenerate fixtures after schema changes, before testing.
status: awaiting-approval
```

[continuous-learning](skills/continuous-learning/SKILL.md) returns up to three proposals, or `NO_LEARNING` if nothing new is worth keeping. Review the evidence and file path. If you agree, approve the specific change in a separate message.

> Apply only the proposed fixture rule to docs/testing.md. Show me the diff.

## What else can I ask?

**Get suggestions after project tasks.** Run this once in each agent where you want suggestions. [Setup](skills/continuous-learning-setup/SKILL.md) adds a user-level instruction. Start a fresh session to check that it’s active.

> Use continuous-learning-setup to suggest lessons after meaningful project tasks. Preserve my existing instructions and verify the setup.

**Improve a project skill.** Use [skill-evolution](skills/skill-evolution/SKILL.md) when a fix involves several repeatable steps.

> Use skill-evolution to propose a patch to our testing skill for the recovery steps we just verified. Show me the diff before applying it.

**Find conflicting instructions.** Give [knowledge-curator](skills/knowledge-curator/SKILL.md) specific files to compare.

> Use knowledge-curator to compare AGENTS.md and docs/testing.md. Flag conflicting or duplicate instructions. Leave both files unchanged.

## Private preferences

Keep personal choices outside your repositories. You can start an optional interview in a **private chat**.

> Use continuous-learning-setup to interview me about how I want to work. Use `~/.config/continuous-learning/personal/PREFERENCES.md` for my profile. Show me the proposed changes before saving anything.

You can skip questions, [review or remove preferences](skills/continuous-learning-setup/references/preferences.md) and keep work and personal profiles separate. The kit stores no chat transcripts. Agent instructions alone cannot restrict file access. [Review the privacy guidance](SECURITY.md) before sharing sensitive information.

## Updating

Check for updates to this kit only.

```sh
npx skills check -g --source hp-net/continuous-learning
```

Review incoming changes and resolve any local edits before updating.

```sh
npx skills update -g --source hp-net/continuous-learning
```

OpenCode can load the bundled instruction directly. If you copied instructions into an agent’s configuration, [review those separately](integrations/opencode/README.md#shared-global-install). Updates leave private profiles untouched.

## License

[MIT](LICENSE.md)
