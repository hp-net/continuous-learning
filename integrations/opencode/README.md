# OpenCode, OpenChamber and interactive agents

OpenChamber uses OpenCode. See the [skill paths](https://opencode.ai/docs/skills/) and [instruction settings](https://opencode.ai/docs/instructions/). Use the actual config location on the host running the agent.

## Shared global install

Use the [quick setup and update commands](../../README.md#quick-setup) for a fresh installation. The CLI needs Node and access to the Git repository. The installed skills are plain Markdown. OpenCode and Codex discover the same four directories under `~/.agents/skills/`. Other compatible agents can also see this root. Choose a host-specific path if isolation is required.

Discovery alone does not activate learning. Run [continuous-learning-setup](../../skills/continuous-learning-setup/SKILL.md) on each requested host. For OpenCode, add this path once to the existing global `instructions` array in `opencode.json` or `opencode.jsonc`, preserving other entries and comments.

```json
{
  "instructions": ["~/.agents/skills/continuous-learning-setup/references/AGENTS-learning-snippet.md"]
}
```

This loads the [bundled instruction](../../skills/continuous-learning-setup/references/AGENTS-learning-snippet.md) directly. Review changes to it before updating. For Codex, merge the section once into the user instruction file below. Copied sections need a separate diff on each upgrade. Start a fresh session to verify discovery and the effective instruction.

## Migrate existing copies

1. Inspect the four kit names in both roots, the relevant CLI lock entries, active instruction references and inline sections. Compare complete directories against their original trusted revision. Stop on unknown ownership, symlinks, conflicting sources or edits and review the diff with the owner.
2. Back up the affected directories, CLI lock and config outside discoverable skill paths. Keep private profiles out of the migration. If a target is already managed, use the scoped [update](../../README.md#updating). Resolve unmanaged files occupying the shared target before running `add`.
3. Install once. Check all four names, source and bundled files against the reviewed revision before moving superseded copies outside discovery. Replace only a verified old instruction reference. Resolve a customized or inline section explicitly before adding another source.
4. Verify one effective copy per name, one instruction per enabled host and unchanged unrelated configuration. On failure, restore the previous files and only the affected lock entries from backup, preserving concurrent edits.

## Manual paths

Copy the four complete directories from a reviewed checkout, including references. For proposal-only learning, merge the bundled section once, preserving existing guidance and fallbacks. [The original template path](../../templates/AGENTS-learning-snippet.md) remains available.

| Host | Global skills | Global instruction file |
| --- | --- | --- |
| OpenCode / OpenChamber | `~/.config/opencode/skills/` | `~/.config/opencode/AGENTS.md` |
| Codex | `~/.agents/skills/` | `${CODEX_HOME:-~/.codex}/AGENTS.md` |
| Claude Code | `~/.claude/skills/` | `~/.claude/CLAUDE.md` |

For an explicit project-only request, use the existing project root (`.agents/skills/`, `.opencode/skills/` or `.claude/skills/`) and project instructions. Global setup leaves projects untouched.

## Use

- "Use continuous-learning to review this completed task. Propose only verified lessons. Do not modify files."
- "Use skill-evolution to propose a focused patch to the existing test skill based on the verified correction."
- "Use knowledge-curator to compare only the sanitized excerpts below. Report any gaps and leave files unchanged." Paste the excerpts in an [isolated session](../../SECURITY.md#enforcement-vs-instructions).

Learning skips general chats, setup and projects that opt out. Keep private preferences in an explicitly selected local file outside repositories. Do not import history or enable automatic knowledge writes.
