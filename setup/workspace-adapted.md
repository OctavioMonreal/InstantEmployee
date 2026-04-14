# Workspace Adapted

**Date:** 2026-04-14
**Project:** InstantEmployee

## Decisions Made

**Stages (3):**
- `01-interview-design` — Design interview protocol and system prompts
- `02-app-development` — Build Streamlit app with all backend components
- `03-testing-and-delivery` — Test, record video, submit to GitHub

**Config created:**
- `_config/tone.md` — Language rules for both chats and UI
- `_config/tech.md` — Stack: Python, Streamlit, Claude Opus 4.6, fpdf2

**Workspace structure:**
- `workspaces/` directory created for generated role workspaces

**Key decisions from interview:**
- Two-chat UI (interviewer blue, employee green, WhatsApp-style)
- Interview is the core product — must be thorough, one Q at a time
- Workspace lives on disk as real folders + markdown
- Employee learns by updating its own .md files
- PDF only for demo
- Pre-installed MCP servers for demo
- Single session, no persistence
