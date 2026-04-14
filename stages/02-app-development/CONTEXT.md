# Stage 02-app-development — Contract

**Job:** Build the complete InstantEmployee Streamlit application with all backend components. No design decisions — implement what Stage 01 designed.

---

## Inputs

| File | Sections to load | Purpose |
|------|-----------------|---------|
| `setup/plan.md` | Architecture, Implementation Plan, File Structure | Complete technical spec |
| `setup/answers.md` | Technical Constraints, Tone and Style | Stack decisions and UI requirements |
| `stages/01-interview-design/output/interviewer-prompt.md` | All | System prompt for interviewer |
| `stages/01-interview-design/output/employee-prompt-template.md` | All | System prompt template for employee |
| `stages/01-interview-design/output/prompt-mapping.md` | All | How workspace maps to prompts |
| `_config/tone.md` | All | UI language rules |
| `_config/tech.md` | All | Stack and dependencies |

---

## Process

1. Create `requirements.txt` — streamlit, anthropic, fpdf2
2. Build `app.py` — Streamlit two-chat UI:
   - Interviewer view (blue/calm, WhatsApp-style bubbles, PDF upload always visible)
   - Employee view (green/warm, same layout, PDF download links, clearly labeled as employee)
   - Transition button: "Your employee is ready. Start working."
   - State management for interview phase vs employee phase
3. Build `interview_protocol.py`:
   - Load interviewer system prompt
   - Manage conversation with Claude API (Opus 4.6)
   - Handle PDF uploads (save to temp, pass content to Claude)
   - Detect interview completion signal from Claude
   - Extract structured interview results for workspace generation
4. Build `workspace_generator.py`:
   - Parse interview results
   - Create `workspaces/[role-name]/` directory structure
   - Generate all .md files (CLAUDE.md, CONTEXT.md, stage contracts, config)
   - Copy uploaded PDFs to appropriate references/ directories
   - Claude decides number of stages and their names
5. Build `employee_engine.py`:
   - Build system prompt dynamically from workspace .md files
   - Manage conversation with Claude API (Opus 4.6)
   - Handle file reading/writing for learning (update .md files on disk)
   - Error recording and instruction updating
   - PDF generation for deliverables (fpdf2)
   - PDF upload handling (ask role-wide vs task-specific)
6. **Audit:** Run the app. Verify:
   - Welcome message appears
   - Interview asks one question at a time
   - Workspace is created on disk with correct structure
   - Employee introduces itself
   - Employee can execute a task and produce PDF
7. **Checkpoint:** Demo the working app for review.

---

## Outputs

| File | Format | Description |
|------|--------|-------------|
| `app.py` | Python | Streamlit chat application (project root) |
| `interview_protocol.py` | Python | Interview logic + Claude API (project root) |
| `workspace_generator.py` | Python | Workspace folder/file creation (project root) |
| `employee_engine.py` | Python | Employee chat + learning engine (project root) |
| `requirements.txt` | Text | Python dependencies (project root) |
