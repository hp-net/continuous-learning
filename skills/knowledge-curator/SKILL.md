---
name: knowledge-curator
description: Use only for read-only audits of existing Markdown rules or Agent Skills for conflicts, duplicates, stale guidance, provenance or consolidation. Skip general writing advice. Load SKILL.md alone. For an audit request with only paths, leave project files unopened and request safe input.
---

# Curate knowledge

**Before any project tool call, identify the evidence that the current content may enter the model.** Use only the operator's brief and trusted host settings. Start with an empty list. Add only:

- sanitized excerpts supplied for review,
- specific current Markdown files the owner explicitly confirms are safe to share with the model, or
- sanitized output from a trusted host filter applied before model access.

A request to audit a file or directory supplies zero items by itself. A previous approval supplies zero items for changed files. Never open a file to decide if it belongs on the list.

**Empty list → stop now.** Do not list paths, check Git, preview files or load the audit procedure. Ask for the scope if missing. For a request like “Find duplicate rules in CONTRIBUTING.md”, reply:

> Review incomplete. Please provide a sanitized excerpt or confirm the current contents of CONTRIBUTING.md are safe to share with the model.

**Nonempty list →** follow the [audit procedure](references/audit.md) only for those items. Report incomplete coverage if any requested material is missing. Never scan for secrets, read private profiles or raw transcripts, or enumerate other repositories. Do not edit, delete, move, archive, publish or sync anything.
