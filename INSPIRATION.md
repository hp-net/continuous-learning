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

## Continuous learning on skills.sh

This follow-up compares selected implementations from the first 100 [search results](https://www.skills.sh/?q=continuous-learning). Some entries share substantial text, for example [ckorhonen](https://github.com/ckorhonen/claude-skills/blob/main/skills/continuous-learning/SKILL.md) and [AlexMikhalev](https://github.com/AlexMikhalev/claude-code-continuous-learning-skill/blob/main/SKILL.md). The [original ECC skill](https://github.com/affaan-m/ECC/blob/main/skills/continuous-learning/SKILL.md) also points readers to its successor. Treat each distinct idea as one candidate regardless of how many listings repeat it.

### Ideas adopted in the kit

1. **Check both sides of a skill's trigger.** [RSC Harness](https://github.com/ericrisco/rsc-harness/blob/main/skills/continuous-learning/SKILL.md) pairs expected and unwanted activations. [Loa](https://github.com/0xHoneyJar/loa/blob/main/.claude/skills/continuous-learning/SKILL.md) checks symptom specificity and false matches. When changing a description in [skill-evolution](skills/skill-evolution/SKILL.md), try two realistic requests without naming the skill. A request to review a proposed skill patch should select it. A request to evaluate whether an applied rule worked should select continuous-learning alone. Check actual selection separately from task success.
2. **Choose a remedy for a recurring error.** [RSC Harness](https://github.com/ericrisco/rsc-harness/blob/main/skills/continuous-learning/SKILL.md) recommends a check when a lesson keeps recurring. The [outcome check](skills/continuous-learning/references/outcomes.md) asks one diagnostic question when a followed rule fails. Can the project verify the invariant directly? If a followed rule still loses leading zeros in the [export example](examples/evaluation.md), suggest an owner review of a round-trip regression test in that project. If the rule was missed, investigate discovery first. Keep the assessment read-only.
3. **Record one misleading failure when it changes the next decision.** [Rohitg00's toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit/blob/main/skills/continuous-learning/SKILL.md) distinguishes anti-patterns from successful techniques. An optional project-only `avoid` line explains why a plausible shortcut failed. For example, a row-count check passed even though an item code changed from `0012` to `12`. Omit unverified guesses and raw logs.
4. **Group complementary rules during an audit.** [ECC v2](https://github.com/affaan-m/ECC/blob/main/skills/continuous-learning-v2/SKILL.md) groups small observations into procedures. Ask [knowledge-curator](skills/knowledge-curator/SKILL.md) to identify verified steps that belong to one recurring project workflow, even when none are duplicates. For example, preserving code types on import and checking them after export may belong in the same procedure. Preserve each step's conditions and ownership. Only recommend consolidation where evidence connects the steps.

The [manual acceptance cases](tests/behavior-cases.md) cover all four ideas. None requires background capture, numerical confidence scores or new write permissions.
