# OpenCode, OpenChamber and interactive agents

OpenChamber uses OpenCode underneath. OpenCode supports project-local `.agents/skills/`, `.opencode/skills/` and compatible `.claude/skills/` directories: see the [OpenCode skills reference](https://opencode.ai/docs/skills/).

## Setup

In the target repo, ask the agent to read the [setup skill](../../skills/continuous-learning-setup/SKILL.md) from the authorized source repository and follow it. It installs the skill folders in one already-used project path, preserves existing instructions and opts in only the requested project.

For manual setup, copy the four complete directories under the source `skills/` into the target project's `.agents/skills/` or `.opencode/skills/`. Do not overwrite a different existing skill. Use the same approach for Codex (`.agents/skills/`) or Claude Code (`.claude/skills/`). No shell script, package manager or hook is required.

## Use

- "Use continuous-learning to review this completed task. Propose only verified lessons; do not modify any files."
- "Use skill-evolution to propose a focused patch to the existing test skill based on the verified correction."
- "Use knowledge-curator to audit the explicitly scoped project docs and skills. Do not modify anything."

For an explicit after-task opt-in, merge [the instruction snippet](../../templates/AGENTS-learning-snippet.md) into your project AGENTS.md. This works as a prompt convention, not a guaranteed post-session hook. Avoid running on every message.

Set user preferences in your authorized agent configuration outside the repo; select the right private/work profile explicitly. Do not use global hooks, history import or automatic writing in version one.
