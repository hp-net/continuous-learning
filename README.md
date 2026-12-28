# Continuous Learning

[![Browse all four skills on skills.sh](https://img.shields.io/badge/skills.sh-4_skills-171717)](https://skills.sh/hp-net/continuous-learning)

Turn a fix you’ve verified into an instruction your coding agent can follow next time. The agent proposes what to change, where it belongs and what evidence supports it. **You decide what gets saved.**

Four portable Markdown skills help you review fixes, improve procedures and check whether mistakes recur. They run in your agent, with no background recording or separate service.

## Quick setup

Install all four skills for **Codex and OpenCode** with Node.js and the [skills CLI](https://skills.sh/docs/cli). OpenChamber uses OpenCode. If you already copied the skills manually, [check the migration guide](integrations/opencode/README.md#migrate-existing-copies) first.

```sh
npx skills add hp-net/continuous-learning -g -a opencode codex --skill '*'
```

The agents share one copy in `~/.agents/skills/`. If you only use one agent, keep just its name after `-a`.

**Installation makes the skills available on demand.** For suggestions after meaningful tasks, start a new session in each agent and send this once.

> Use continuous-learning-setup to enable lesson suggestions after project tasks. Preserve my existing instructions. Check which skills are available, whether suggestions are enabled and whether a private profile is connected.

[Setup](skills/continuous-learning-setup/SKILL.md) configures user-level instructions. Start a fresh session to pick up the change. [Private preferences](#private-preferences) are optional and need a separate choice.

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
next-check: On the next schema change, check for stale fixtures on the first test run.
status: awaiting-approval
```

[continuous-learning](skills/continuous-learning/SKILL.md) returns up to three proposals, or `NO_LEARNING` if nothing new is worth keeping. Review the evidence and file path. If you agree, approve the specific change in a separate message.

> Apply only the proposed fixture rule to docs/testing.md. Show me the diff.

## What else can I ask?

**Did the rule help?** Supply [comparable first attempts](examples/evaluation.md#did-a-specific-mistake-recur) so the agent can distinguish a missed instruction from a rule that failed even when followed.

> Use continuous-learning to evaluate the fixture rule in docs/testing.md. Before the change, stale fixtures broke both first runs. Afterward, two first runs passed and one failed when regeneration was skipped. What should we check next?

**Improve a project skill.** Use [skill-evolution](skills/skill-evolution/SKILL.md) when a fix involves several repeatable steps.

> Use skill-evolution to propose a patch to our testing skill. Show the diff and two example requests, one that should trigger the skill and one that should skip it.

**Review project instructions.** Paste sanitized excerpts into [knowledge-curator](skills/knowledge-curator/SKILL.md) in a session without access to the original files. For a larger review, [isolate a checked copy](SECURITY.md#enforcement-vs-instructions) and specify which current files are safe to share with the model.

> Use knowledge-curator to compare only these sanitized excerpts. The project guide says “Run all tests before each commit.” The testing guide says “Run only unit tests before each commit.” Flag any conflict and suggest how to resolve it. Leave files unchanged.

## Private preferences

Keep personal choices outside your repositories. **Saving a profile alone won’t make your agent use it in future sessions.** In a private chat, choose the prompt that fits.

**I’m starting from scratch**

> Use continuous-learning-setup to interview me about how I want to work. Use `~/.config/continuous-learning/personal/PREFERENCES.md` for my profile. Show me the changes before saving, then help me connect it for future private personal sessions.

**I already have a profile**

> Use continuous-learning-setup to connect `~/.config/continuous-learning/personal/PREFERENCES.md` for private personal sessions in this agent. Show the configuration diff first. Leave the profile untouched.

Replace the example path with yours. [Connecting](skills/continuous-learning-setup/references/connect.md) adds a pointer and any missing reading rules to private user instructions after your approval. You can use preferences without enabling lesson suggestions. Never add the profile itself to an agent’s startup files.

If personal and work sessions share the same settings, choose the profile for one private task at a time. An agent that cannot safely filter the file must skip personalization.

> For this private task only, use relevant preferences from `~/.config/continuous-learning/personal/PREFERENCES.md` under the Continuous Learning reading rules. Skip if you cannot filter before reading. Leave my settings unchanged.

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
