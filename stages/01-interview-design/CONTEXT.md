# Stage 01-interview-design — Contract

**Job:** Design the interview protocol and system prompts that power both the interviewer and employee chats. No code — only the prompts and logic specs that Stage 02 will implement.

---

## Inputs

| File | Sections to load | Purpose |
|------|-----------------|---------|
| `setup/plan.md` | Interview Protocol, Employee Behavior | Full spec of how both chats work |
| `setup/answers.md` | All | Every decision from the planning interview |
| `_config/tone.md` | All | Language rules for both chats |

---

## Process

1. Design the **interviewer system prompt** — the instructions Claude receives when conducting the role interview. Must encode:
   - Welcome message (explain process, ask for patience, frame as training a person)
   - One question at a time, always
   - Role-specific questions using Claude's domain knowledge
   - Vague answer detection: push for specifics, 3 attempts max, then offer skip with warning
   - Last question asks for PDF uploads
   - "Anything I missed?" before summary
   - Detailed summary for employer confirmation
   - Signal when interview is complete

2. Design the **employee system prompt template** — the base instructions every employee gets, with slots filled from the workspace. Must encode:
   - Introduction (role summary, "ask me like a real employee")
   - Show thinking and work process
   - Follow stage contracts from workspace
   - First time doing a task → write process .md
   - Error learning: ask what's wrong, fix, update instructions, record mistake
   - Getting stuck: brief employer, present options, save decision
   - Extended thinking: document complex solutions
   - PDF upload handling: ask if role-wide or task-specific

3. Design the **workspace-to-prompt mapping** — how workspace .md files become the employee's system prompt at runtime.

4. **Audit:** Verify both prompts encode every behavior specified in `setup/answers.md`. No behavior should require guessing.

5. **Checkpoint:** Present prompts for review.

---

## Outputs

| File | Format | Description |
|------|--------|-------------|
| `output/interviewer-prompt.md` | Markdown | Complete system prompt for the interviewer Claude |
| `output/employee-prompt-template.md` | Markdown | System prompt template with workspace slots |
| `output/prompt-mapping.md` | Markdown | How workspace files map to employee prompt sections |
