# InstantEmployee

**Describe the role. Get the employee.**

InstantEmployee turns any job description into an AI employee — no code, no frameworks, no developer needed. A business owner describes the role they need through a natural conversation, and the system creates a fully functional AI employee that learns, improves, and delivers real work.

## The Problem

There's a massive disconnect between AI capability and AI accessibility. Claude can already do most knowledge work when given the right context. But non-technical business owners — accountants, lawyers, real estate brokers — have no way to harness this power. Meanwhile, developers are building custom AI agents that break on every model update.

## The Insight

**You don't need to build AI agents. You need to write job descriptions.**

Claude IS the agent. What it needs isn't a framework — it's structured context. The folder structure IS the employee's brain. Markdown files are its training manual. No code required.

## How It Works

1. **Describe the role** — A hiring consultant interviews you about the position, one question at a time, just like you'd train a real person
2. **Workspace is created** — Folders and markdown files are generated on disk — the employee's complete job knowledge
3. **Your employee works** — Ask them anything. They think out loud, deliver PDFs, search the web, and learn from mistakes

## Features

- **Thorough interview** — Claude pushes back on vague answers until it truly understands the role
- **Real workspace on disk** — The employee's knowledge is stored as readable markdown files in folders
- **Professional PDF output** — Documents generated via LaTeX with proper formatting
- **Web search** — Employees can look up current information when needed
- **Learning from mistakes** — When corrected, the employee updates its own instructions permanently
- **Multiple employees** — Hire as many as you need, switch between them in the sidebar
- **Session persistence** — Interviews and conversations survive page refreshes

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Make sure LaTeX is installed (for PDF generation)
sudo apt install texlive-latex-base texlive-latex-recommended texlive-fonts-recommended texlive-latex-extra

# Set your API key
export ANTHROPIC_API_KEY=your-key-here

# Run
streamlit run app.py
```

## Architecture

```
Chat UI (Streamlit)          Workspace on Disk
┌──────────────────┐         ┌──────────────────────┐
│ Interviewer Chat  │────────>│ workspaces/[role]/    │
│ (blue, friendly)  │  creates│ ├── CLAUDE.md         │
└──────────────────┘         │ ├── _config/           │
                             │ ├── stages/            │
┌──────────────────┐         │ │   ├── 01-task/       │
│ Employee Chat     │<───────│ │   └── 02-task/       │
│ (green, working)  │  reads │ ├── errors/            │
└──────────────────┘         │ └── knowledge/         │
                             └──────────────────────┘
```

The chat is just the face. The brain lives in the file system.

## Built With

- [Claude Opus 4.6](https://www.anthropic.com) — The AI behind every employee
- [Streamlit](https://streamlit.io) — Chat UI
- [LaTeX](https://www.latex-project.org) — Professional document output
- [ICM (Interpretable Context Methodology)](CLAUDE.md) — Folder structure as agent architecture

## Built at the Anthropic Hackathon, April 2026
