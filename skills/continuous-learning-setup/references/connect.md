# Connect a private profile

Use only on the owner's explicit request in private. This is a user instruction change. Do not open, search for, create or edit profile data. Saving preferences and authorizing their use in future sessions are separate decisions.

1. Establish the host and intended private context. Never infer a context from a repository name. If the host cannot distinguish this context from work, shared or unattended runs, stop before proposing a persistent selection. In a private task the owner can say “Use my selected profile at `<path>` for this private task only.” Even then, skip personalization without the bounded rules and a reader that can enforce them.
2. Use the exact external profile path selected by the owner. Check only relevant user instructions and existing references. Stop on unclear ownership or links outside the authorized scope. Keep the selection in a user-owned section or a context-specific private instruction file. For OpenCode, that file can be referenced alongside the bundled instruction. Never load the profile itself as an instruction. Never edit a managed skill, shared cockpit, project file or template to store a selection.
   - Require the [bounded reading rules](AGENTS-learning-snippet.md). If absent, include the complete passage from “Before any profile access” through “Respect opt-outs from memory suggestions.” in the same proposed diff. Do not enable lesson suggestions as a side effect. If the full instruction is enabled later, keep one copy of the rules and preserve the selection.
3. Show the exact proposed configuration diff and affected paths privately. Use one selection per authorized context. Preserve other settings, fallbacks and references. Skip identical entries. Surface conflicting or broader instructions for owner review. Explain that a host without a bounded reader must skip personalization.
4. Only after explicit approval of that diff and those paths, recheck the configuration. Stop on changes or uncertain ownership. Apply only the approved configuration, verify the diff and report it as configured. Do not read the profile to test it. Recommend a fresh session with synthetic data to verify actual behavior.

Example user instruction for an isolated personal environment, with placeholders replaced privately:

```markdown
## Private profile selection

Only in <owner-selected private context>, use <selected external profile path>
for relevant tasks under the Continuous learning bounded reading rules.
Skip if those rules are missing, the context is unclear, the run is shared
or unattended, or the owner opts out. Never load the entire file.
```

For disconnection, stop using the selection immediately in this conversation. Skip connection prerequisites. Follow the same preview and approval steps to remove only that selection and any reference used exclusively by it, preserving reading rules, other contexts and the profile itself. Explain that another active session may still have the prior instructions.
