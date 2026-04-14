# Stage 03-testing-and-delivery — Contract

**Job:** Test the app end-to-end with the real estate demo, fix issues, record the 2-minute video, write README, push to GitHub.

---

## Inputs

| File | Sections to load | Purpose |
|------|-----------------|---------|
| `setup/plan.md` | Video Plan, Testing Plan, Demo Scenario | What to test and record |
| `setup/answers.md` | Deliverables, Success Criteria | Acceptance bar |
| All Python files in project root | All | The working application |
| `_config/` | All | Project settings |

---

## Process

### Testing
1. Start Streamlit app fresh
2. Test Run 1 — Real Estate Agent:
   - Full interview as a Miami real estate broker
   - Verify workspace created on disk with correct structure
   - Verify stage names reflect real estate tasks
   - Give task: "Write a listing for a 3BR/2BA in Coral Gables, 1800 sqft, pool, $750K"
   - Verify employee shows thinking, produces PDF
   - Test error correction: "This is too formal, make it casual"
   - Verify instructions update on disk
3. Test Run 2 — Different role (bookkeeper or content marketer):
   - Verify completely different stage structure
   - Verify interview adapts questions to new domain

### Quality Checklist
- [ ] Welcome message appears on first load
- [ ] One question at a time, always
- [ ] Pushes back on vague answers
- [ ] Skip option after 3 attempts
- [ ] PDF upload works
- [ ] Summary is detailed and accurate
- [ ] Transition button works
- [ ] Employee introduces itself
- [ ] Shows thinking during tasks
- [ ] PDF download link works
- [ ] Error correction updates .md files
- [ ] Workspace readable in VS Code

### Video Recording
- Screen record the real estate demo
- Fast-forward through interview to show depth
- Show VS Code with workspace structure
- Show employee executing a task
- Add text captions (no voiceover)
- Keep to 2 minutes

### Submission
- Write README.md explaining InstantEmployee
- Push to GitHub
- Submit video + repo link

---

## Outputs

| File | Format | Description |
|------|--------|-------------|
| `README.md` | Markdown | GitHub repo documentation |
| Video file | MP4 | 2-minute demo video |
| GitHub repo | — | Public repository with all code |
