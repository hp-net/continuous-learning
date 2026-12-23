# Design inspiration and references

Research snapshot: 2026-12-22. No source code or skill text was copied from these projects. Links are reference material; installation of third-party packages is not required.

| Project | Adopted design idea | Deliberately omitted |
| --- | --- | --- |
| [NousResearch/Hermes Agent](https://github.com/NousResearch/hermes-agent) | Separate durable facts/preferences from procedural skills; learn from verified corrections, propose small edits; periodic curation and approval | Agent runtime, automatic history extraction, external memory providers |
| [OpenCode Self Improve](https://github.com/Svtter/opencode-self-improve) | Distinct extraction, quality review and reuse phases; judge accuracy, usefulness and duplication | Background hooks after every turn, SQLite skill storage and automatic writes |
| [Agent Autolearn](https://github.com/ericmjl/agent-autolearn) | Observe corrections, promote repeatable rules after evidence, curate separately | A global observation database or implicit escalation into user/project instructions |
| [Hindsight](https://github.com/vectorize-io/hindsight) | Keep scope explicit; distinguish retain/recall/reflect rather than replaying full transcripts | Database, embeddings, automatic ingestion or external service in the first version |
| [Letta](https://docs.letta.com/configuration/memory) | Versioned and reviewable memory, consolidation as a separate task | Dedicated agent state or background service |

Integration references:

- [Cezar reference](https://github.com/open-mercato/cezar/blob/main/docs/reference.md): project skill locations, workflow steps, Git worktrees and review.
- [OpenCode skills](https://opencode.ai/docs/skills/): project/global directories and on-demand selection.
- [Agent Skills format](https://agentskills.io/specification): portable Markdown with name and description in frontmatter.

Our main decisions: Markdown-only knowledge, no automatic capture, reuse existing project knowledge destinations, no runtime or installer dependency, explicit owner approval, private/work separation, measurable outcome before promotion.
