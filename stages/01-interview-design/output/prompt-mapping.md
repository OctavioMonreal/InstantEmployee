# Workspace-to-Prompt Mapping

How workspace files on disk map to the employee's system prompt at runtime.

---

## Mapping Table

| Template Slot | Workspace File | What to Extract |
|--------------|---------------|-----------------|
| `{role_title}` | `workspaces/[role]/CLAUDE.md` | Role title from first heading |
| `{company_name_or_context}` | `workspaces/[role]/_config/standards.md` | Company name or context |
| `{role_summary}` | `workspaces/[role]/CLAUDE.md` | Role overview section |
| `{role_summary_brief}` | `workspaces/[role]/CLAUDE.md` | First paragraph of role overview |
| `{daily_tasks}` | `workspaces/[role]/CLAUDE.md` | Daily tasks section (bulleted list) |
| `{success_criteria}` | `workspaces/[role]/CLAUDE.md` | Success criteria section |
| `{guardrails}` | `workspaces/[role]/CLAUDE.md` | Guardrails section |
| `{approval_gates}` | `workspaces/[role]/CLAUDE.md` | Approval gates section |
| `{company_standards}` | `workspaces/[role]/_config/standards.md` | Full file contents |
| `{reference_documents}` | `workspaces/[role]/references/` | List all files in directory with descriptions |

## Dynamic Context Loading

Beyond the template slots, the employee also loads:

1. **Stage contracts** — When the employee identifies a task type, it reads the matching `stages/NN-[task]/CONTEXT.md` for process instructions.

2. **Process files** — If a `stages/NN-[task]/process.md` exists (written after first execution), load it as the known procedure for that task type.

3. **Error logs** — If `errors/` contains entries relevant to the current task type, load them as things to avoid.

4. **Task-specific references** — If `stages/NN-[task]/references/` contains PDFs or docs, reference them for the current task.

## Build Order (at runtime)

1. Read `CLAUDE.md` → fill core template slots
2. Read `_config/standards.md` → fill company standards
3. List `references/` → fill reference documents
4. Assemble the base system prompt
5. When a task comes in: identify the matching stage, load its CONTEXT.md and process.md
6. Append stage-specific context to the system prompt for that API call
