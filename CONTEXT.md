# CONTEXT.md — Task Router

## Project: InstantEmployee

**Tagline:** Describe the role. Get the employee.

---

## Routing Table

| If the task involves... | Go to |
|------------------------|-------|
| Interview protocol, system prompts, question flow, welcome message, vague-answer logic | `stages/01-interview-design/` |
| Streamlit UI, Claude API, workspace generation, employee engine, PDF handling, MCP servers | `stages/02-app-development/` |
| Test runs, bug fixes, video recording, README, GitHub repo | `stages/03-testing-and-delivery/` |
| Tone rules, tech stack decisions | `_config/` |

## Stage Summary

| Stage | Job | Input | Output |
|-------|-----|-------|--------|
| `01-interview-design` | Design the interview protocol and system prompts for both chats | `setup/plan.md`, `setup/answers.md` | Interview system prompt, employee system prompt template, question flow spec |
| `02-app-development` | Build the Streamlit app with all backend components | Stage 01 outputs, `_config/` | `app.py`, `interview_protocol.py`, `workspace_generator.py`, `employee_engine.py`, `requirements.txt` |
| `03-testing-and-delivery` | Test end-to-end with real estate demo, record video, submit | Stage 02 outputs | Tested app, 2-min video, `README.md`, GitHub repo |

## Next step

Read the relevant stage's `CONTEXT.md` for the full contract.
