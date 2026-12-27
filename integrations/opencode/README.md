# OpenCode, OpenChamber and interactive agents

OpenChamber uses OpenCode underneath. OpenCode supports global and project-local skill and instruction directories: see the [skills reference](https://opencode.ai/docs/skills/) and [instructions reference](https://opencode.ai/docs/instructions/).

## Default: global setup

In **any** OpenChamber/OpenCode chat (including an empty chat), ask the agent to read the [setup skill](../../skills/continuous-learning-setup/SKILL.md) from the authorized source repository and follow it. No project selection is required.

| Harness | Global skills | Global instructions |
| --- | --- | --- |
| OpenCode / OpenChamber | `~/.config/opencode/skills/` | `~/.config/opencode/AGENTS.md` |
| Codex CLI | `~/.agents/skills/` | `${CODEX_HOME:-~/.codex}/AGENTS.md` |
| Claude Code | `~/.claude/skills/` | `~/.claude/CLAUDE.md` |

For shared OpenCode/Codex discovery, `~/.agents/skills/` is also supported by OpenCode. Choose one compatible root, not duplicate copies. Honor the agent host's real config location when customized. The setup skill merges the [learning instruction](../../templates/AGENTS-learning-snippet.md) without replacing existing instructions or shadowing an existing fallback. Start a new session if required for changes to take effect.

This makes the skills available across projects for that user and enables proposal-only learning after meaningful approved project work. It does not add files to any project by default. Do not enable learning for projects that prohibit it; nothing is retained or written automatically.

For manual setup, copy the four complete skill directories into that global root and append the generic instruction section to the applicable user-level instruction file. Never overwrite a modified skill or existing instruction. For project-local-only setup, explicitly request it; use the existing project skill root (`.agents/skills/`, `.opencode/skills/`, or `.claude/skills/`).

## Use

- "Use continuous-learning to review this completed task. Propose only verified lessons; do not modify any files."
- "Use skill-evolution to propose a focused patch to the existing test skill based on the verified correction."
- "Use knowledge-curator to audit the explicitly scoped project docs and skills. Do not modify anything."

The global instruction relies on the agent following it. Learning skips general chats and setup. In a private project task, the agent may ask once about a standing choice or repeated style correction. Keep any private preferences in an explicitly selected local file outside repositories. Do not import history or enable automatic knowledge writes.
