# OpenCode, OpenChamber and interactive agents

OpenChamber uses OpenCode underneath. Install the kit into the project's shared `.agents/skills/` directory, or `.opencode/skills/` if your setup uses OpenCode-specific skills. OpenCode supports both per its [skills documentation](https://opencode.ai/docs/skills/). Do not duplicate the kit at multiple discovered paths unless your configuration requires it.

```bash
python3 tools/install.py --project ~/Develop/my-project --target agents --apply
```

Use the agent's natural-language skill invocation:

- "Use continuous-learning to review this completed task. Propose only verified lessons; do not modify any files."
- "Use skill-evolution to propose a focused patch to the existing test skill based on the verified correction."
- "Use knowledge-curator to audit the explicitly scoped project docs and skills. Do not modify anything."

For an explicit after-task opt-in, merge [the instruction snippet](../../templates/AGENTS-learning-snippet.md) into your project AGENTS.md. This works as a prompt convention, not a guaranteed post-session hook. Avoid running on every message. For Codex/Claude Code use the compatible skill location and the same explicit invocation. On tools lacking skill discovery, provide the relevant SKILL.md and its referenced files manually.

Set user preferences in your authorized agent configuration outside the repo; select the right private/work profile explicitly. Do not use global hooks, history import or automatic writing in version one.
