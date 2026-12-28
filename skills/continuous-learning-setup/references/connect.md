# Connect a private profile

Use only on the owner's explicit request in private. This is a user instruction change. Do not open, search for, create or edit profile data. Saving preferences and authorizing their use in future sessions are separate decisions.

1. Establish the host and intended private context (work or personal). For OpenChamber, use the OpenCode host, which may be remote. Never infer context from a repository name. If the host cannot separate the chosen context from other contexts, shared or unattended runs, stop before proposing a persistent selection. In a private task the owner can say “Use my selected profile at `<path>` for this private task only.” Even then, skip personalization without the bounded rules and a reader that can enforce them.
   - If given only a name, suggest `~/.config/continuous-learning/work/PREFERENCES.md` for `work` or `~/.config/continuous-learning/personal/PREFERENCES.md` for `personal`. Ask once for confirmation of the proposed path and any missing scope. Reuse answers already given. A suggestion says nothing about whether the file exists. Wait for the owner's choice without checking the file. Handle explicit initialization separately under [private preferences](preferences.md).
2. Use the exact external profile path selected by the owner. Check only relevant user instructions and existing references. Stop on unclear ownership or links outside the authorized scope. Keep the selection in a user-owned section or a context-specific private instruction file. For OpenCode, that file can be referenced alongside the bundled instruction. Never load the profile itself as an instruction. Never edit a managed skill, shared cockpit, project file or template to store a selection.
   - Require the [bounded reading rules](AGENTS-learning-snippet.md). If absent, include the complete passage from “Before any profile access” through “Respect opt-outs from memory suggestions.” in the same proposed diff. Do not enable lesson suggestions as a side effect. If the full instruction is enabled later, keep one copy of the rules and preserve the selection.
3. Show the exact proposed configuration diff and affected paths privately. Use one selection per authorized context. Preserve other settings, fallbacks and references. Skip identical entries. Surface conflicting or broader instructions for owner review. Explain that a host without a bounded reader must skip personalization.
4. Only after explicit approval of that diff and those paths, recheck the configuration. Stop on changes or uncertain ownership. Apply only the approved configuration and verify the diff. Give the [personalization result](../SKILL.md#5-verify-and-hand-off). Suggest asking “Is this agent configured to use my preferences? Check instructions only.” in a fresh private chat. Do not read the profile to test it. Use synthetic data for separate behavior tests.

For example, on a dedicated private work OpenCode host with the bundled rules already active, propose a user-owned `~/.config/opencode/continuous-learning-work.md` and add its path once to the existing `instructions` array. Keep `PREFERENCES.md` out of that array.

Example user instruction for an isolated environment, with placeholders replaced privately:

```markdown
## Private profile selection

Only in <owner-selected private context>, use <selected external profile path>
for relevant tasks under the Continuous learning bounded reading rules.
Skip if those rules are missing, the context is unclear, the run is shared
or unattended, or the owner opts out. Never load the entire file.
```

For disconnection, stop using the selection immediately in this conversation. Skip connection prerequisites. Follow the same preview and approval steps to remove only that selection and any reference used exclusively by it, preserving reading rules, other contexts and the profile itself. Explain that another active session may still have the prior instructions.
