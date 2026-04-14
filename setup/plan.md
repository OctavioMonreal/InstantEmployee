# Plan: InstantEmployee

## Context

**Problem:** Massive disconnect between AI capability and AI accessibility. Claude can do most knowledge work when given the right context and tools. But non-technical business owners — accountants, lawyers, real estate brokers — have no way to harness this. Developers are building custom AI agents that break on every model update. The people who NEED AI can't code, and the agents developers build are fragile and narrow.

**Insight:** Claude IS the agent. What it needs isn't a framework — it's structured context. Markdown files in folders. The equivalent of a job description, company handbook, and work instructions. The folder structure IS the employee's brain.

**Project:** InstantEmployee — a system where Claude interviews a business owner about ANY role, generates a complete workspace (folders + markdown on disk), and then executes tasks as that employee. The chat UI is just the friendly face. The brain lives in the file system.

**Tagline:** "Describe the role. Get the employee."

**Audience:** Anthropic / AI-focused judges. One judge specifically said bridging the gap between AI and non-technical users would be valued.

**Deliverable:** 2-minute video (screen recording + text captions) + GitHub repo.

**Time budget:** 6 hours total. ~2-3h planning, ~2h building, ~1h testing + recording.

---

## Architecture

### Three Layers

1. **The ICM Template** (already exists) — The factory. The methodology that makes everything possible. CLAUDE.md stays as-is as the developer-facing engine for building the project.

2. **The Streamlit Chat UI** (what we build) — Two-chat interface. Interviewer (blue/calm) and Employee (green/warm). WhatsApp-style. The employer never sees the file system. The chat is the ONLY interface they touch.

3. **The Workspace on Disk** (what Claude creates and reads) — Real folders and markdown files. The employee's brain. Created during the interview, read and updated during task execution. Visible in VS Code for the demo video but hidden from the employer.

### System Flow

```
┌─────────────────────────────────────────────────────┐
│                  STREAMLIT APP                       │
│                                                     │
│  ┌─────────────────┐    ┌─────────────────────────┐ │
│  │  INTERVIEWER     │    │  EMPLOYEE               │ │
│  │  (blue chat)     │───>│  (green chat)           │ │
│  │                  │    │                          │ │
│  │  Welcome msg     │    │  Intro + role summary   │ │
│  │  1 Q at a time   │    │  Shows thinking         │ │
│  │  PDF upload      │    │  PDF download links     │ │
│  │  Summary + confirm│    │  Learns from mistakes   │ │
│  └────────┬─────────┘    └────────┬────────────────┘ │
│           │                       │                   │
│     "Your employee               │                   │
│      is ready" button            │                   │
└───────────┼───────────────────────┼───────────────────┘
            │                       │
            ▼                       ▼
┌─────────────────────────────────────────────────────┐
│              WORKSPACE ON DISK                       │
│                                                      │
│  workspaces/[role-name]/                             │
│  ├── CLAUDE.md            (role instructions)        │
│  ├── CONTEXT.md           (task routing)             │
│  ├── _config/                                        │
│  │   ├── standards.md     (company rules/voice)      │
│  │   └── tools.md         (MCP servers needed)       │
│  ├── references/                                     │
│  │   └── [uploaded PDFs and extracted content]        │
│  ├── errors/                                         │
│  │   └── [mistake logs + corrections]                │
│  └── stages/                                         │
│      ├── 01-[task-type]/                             │
│      │   ├── CONTEXT.md   (how to do this task)      │
│      │   ├── references/  (task-specific docs)       │
│      │   └── output/      (deliverables)             │
│      └── NN-[task-type]/                             │
│          └── ...                                     │
└──────────────────────────────────────────────────────┘
```

### Key Architectural Rules

- **Chat = face, workspace = brain.** The Streamlit app ONLY passes messages. Claude's instructions come from reading the workspace markdown files.
- **Employer never sees the file system.** The folder structure is invisible to them.
- **Claude decides the stage structure.** Based on the interview, Claude designs custom stages for each role. No fixed template.
- **The workspace is the living documentation.** Task processes are written as .md files on first execution. Mistakes update those files. The employee gets better over time.
- **PDFs uploaded during interview:** Claude asks if each is role-wide or task-specific, stores accordingly in `references/` or `stages/NN/references/`.

---

## Implementation Plan

### Component 1: Streamlit Chat App (`app.py`)

**Tech:** Streamlit (Python), Claude API (Opus 4.6), single-page app.

**Two views in one page:**
- **Interviewer view** — blue color scheme, WhatsApp-style chat bubbles, PDF upload button always visible
- **Employee view** — green color scheme, same layout, PDF download links for deliverables

**Transition:** After interview confirmation, a button appears: "Your employee is ready. Start working." Clicking switches the view. Same page, no navigation.

**UI requirements:**
- Friendly, familiar, non-technical. Rounded bubbles, light backgrounds.
- Upload button always visible (PDF only for demo)
- Download links for employee output (PDF)
- No technical jargon anywhere in the UI

**Backend logic:**
- Interviewer system prompt: loaded from the interview protocol files
- Employee system prompt: dynamically built from reading the generated workspace files on disk
- All file operations (creating workspace, updating .md files, saving PDFs) happen via Python behind the Streamlit app
- Claude API calls use Opus 4.6

### Component 2: Interview Protocol

**The interview is the core product.** It must be perfect.

**Welcome message:**
"Hi! Thanks for taking the time to do this. I'm going to ask you a lot of questions about the role you need filled — one at a time. Some might feel obvious, some might feel tedious, but here's why it matters: I need to understand this role the same way a new hire would on their first day. If I guess instead of asking, your employee will make mistakes. The more specific you are, the better they'll perform. This will take a while. That's normal — it means we're being thorough. Ready?"

**Interview rules:**
1. **One question at a time.** Never batch questions.
2. **Role-specific questions.** Claude uses its knowledge of the role to ask targeted, domain-specific questions. Not generic.
3. **Frame as training a person.** "If you were training someone for this role, what would they need to know about [X]?"
4. **Never accept vague answers.** Push for specifics. "You said they handle client communication — what exactly does that mean? Phone? Email? What tone? How fast?"
5. **3 attempts max on vague answers.** After 3 tries, offer the option to skip with a warning: "I'll do my best with this, but I might make mistakes here since I'm not fully clear. We can always come back to it."
6. **Last question:** Explicitly ask the employer to upload any PDF documents the employee would need for the job.
7. **"Anything I missed?"** — Before the summary, ask: "Is there anything important about this role that I didn't ask about?"
8. **Detailed summary.** Present a full debrief of everything learned: tasks, success criteria, approval gates, tools, documents, standards, guardrails. The employer confirms or corrects before the employee is created.

**What the interview extracts (maps to workspace):**
| Interview Topic | Workspace Location |
|---|---|
| Role description + daily tasks | `CLAUDE.md`, stage structure |
| Success criteria | Stage CONTEXT.md audit conditions |
| Approval gates / when to ask | `CLAUDE.md` invariant rules |
| Tools needed | `_config/tools.md`, MCP server config |
| Company voice/standards | `_config/standards.md` |
| Guardrails (never do X) | `CLAUDE.md` invariant rules |
| Uploaded PDFs (role-wide) | `references/` |
| Uploaded PDFs (task-specific) | `stages/NN/references/` |

### Component 3: Workspace Generator

After interview confirmation, Claude generates the complete workspace on disk.

**Process:**
1. Create `workspaces/[role-name]/` directory
2. Generate `CLAUDE.md` — role-specific instructions including: role summary, how to do the job, approval gates, guardrails, error learning protocol
3. Generate `CONTEXT.md` — routing table for task types
4. Generate `_config/standards.md` — company voice, rules, compliance
5. Generate `_config/tools.md` — what MCP servers this role uses
6. Copy uploaded PDFs to appropriate `references/` directories
7. Generate stage directories based on identified task types, each with:
   - `CONTEXT.md` — how to do this type of task
   - `references/` — relevant docs
   - `output/` — where deliverables go
8. Generate `errors/` directory for mistake tracking

**Claude decides:** Number of stages, stage names, stage structure — all based on interview answers. No fixed template.

### Component 4: Employee Behavior

**Introduction:** When the employee chat opens, it reads its workspace and introduces itself:
"Hi! I'm your new [role title]. Here's what I understand about my job: [summary]. Ask me anything you'd ask a real employee — I'm ready to work."

**Task execution:**
1. Employer describes a task in the chat
2. Employee shows its thinking and work process (naturally, like talking through what it's doing)
3. Employee follows the relevant stage contract from the workspace
4. First time doing a task type → writes the process as a .md file in the stage
5. Delivers output as a downloadable PDF link in the chat

**Error learning:**
1. Employer says "this is wrong"
2. Employee asks specifically: what is wrong and what was the expected output?
3. Employee fixes the work
4. Employee updates the stage .md instructions
5. Employee records the mistake in `errors/` with what went wrong and the correction
6. Never makes the same mistake again (instructions are updated)

**Getting stuck:**
1. Employee briefs the employer: "I was working on X, and I got stuck because Y"
2. Presents options: "Here's what I think we could do: A, B, or C. What do you think?"
3. Saves the employer's decision to the correct .md file
4. Continues working

**Extended thinking:**
If Claude reasons through something complex (high token consumption), it writes a .md file documenting specifically how to solve that type of problem. Next time, it has the answer immediately.

**PDF handling:**
When employer uploads a PDF during a task, employee asks: "Is this something I need just for this task, or something I'll need for any task in this role?" Saves to the correct location.

### Component 5: MCP Servers (Pre-installed for Demo)

For the real estate agent demo, pre-install:
- **Web search** — for looking up property data, comparable listings, market trends
- **File system** — for reading/writing workspace files
- **PDF generation** — for creating deliverable documents

Architecture is designed so the interview captures tool needs and maps them to MCP servers. For the demo, we pre-install rather than auto-discover.

---

## File Structure (What We Build)

```
Project_Claude_Hackathon/
├── CLAUDE.md                          # ICM template (stays as-is — the factory)
├── CONTEXT.md                         # ICM routing (stays as-is)
├── setup/
│   ├── plan.md                        # This project's plan
│   └── answers.md                     # Interview answers (this conversation)
├── _config/                           # ICM config
├── stages/                            # ICM stages (for building the project)
├── shared/
├── skills/
├── app.py                             # Streamlit chat application
├── interview_protocol.py              # Interview logic + Claude API integration
├── workspace_generator.py             # Creates workspace folders + .md files on disk
├── employee_engine.py                 # Employee chat logic + workspace reading/writing
├── requirements.txt                   # Python dependencies
├── workspaces/                        # Generated role workspaces live here
│   └── [role-name]/                   # (created at runtime)
└── README.md                          # GitHub repo documentation
```

---

## Video Plan (2 minutes)

**Format:** Screen recording + text captions. No voiceover.

**0:00–0:15 — The Hook (text captions over dark background)**
"Everyone's building AI agents. Custom code. Frameworks. APIs."
"But the people who actually NEED AI... can't code."
"What if you didn't need code at all?"

**0:15–0:25 — The Thesis**
"What if the only thing between a business owner and an AI employee was... a conversation?"
"Introducing InstantEmployee."

**0:25–0:45 — The Interview (fast-forward)**
Screen recording of the interviewer chat. Show the welcome message, then fast-forward through questions. Pause briefly on 2-3 key moments to show depth (Claude pushing back on a vague answer, asking for documents). Text caption: "One conversation. Every detail captured."

**0:45–1:05 — The Workspace (VS Code)**
Switch to VS Code showing the folder structure being created. Zoom into a CONTEXT.md file to show it's readable plain English. Text caption: "No code. Just folders and plain text. The folder structure IS the employee."

**1:05–1:45 — The Employee Working**
Switch to the employee chat (green). Show the employer giving a real task. The employee thinks through it, shows its process, delivers a PDF. Text caption: "A real employee. Built from a conversation."

**1:45–2:00 — The Close**
"InstantEmployee. Describe the role. Get the employee."
"Stop building AI agents. Start writing job descriptions."

---

## Testing Plan

### Test Run 1: Real Estate Agent (primary demo for video)
1. Start Streamlit app fresh
2. Go through full interview as a real estate broker
3. Verify: workspace created on disk with correct structure
4. Verify: stage names reflect real estate tasks (listings, client outreach, market analysis)
5. Verify: employee introduces itself correctly
6. Give a task: "Write a listing description for a 3BR/2BA home in Miami"
7. Verify: employee shows thinking, produces PDF, saves process to .md
8. Give a bad-output scenario: "This is too formal, make it casual"
9. Verify: employee asks what's wrong, fixes it, updates instructions

### Test Run 2: Different Role
1. Start fresh with a different role (bookkeeper or content marketer)
2. Verify: completely different stage structure (proves it's not templated)
3. Verify: interview adapts its questions to the new domain

### Quality Checks
- [ ] Welcome message appears on first load
- [ ] One question at a time, always
- [ ] Claude pushes back on vague answers (test with "they do stuff")
- [ ] Skip option appears after 3 attempts
- [ ] PDF upload works
- [ ] Summary is detailed and accurate
- [ ] "Your employee is ready" button appears after confirmation
- [ ] Employee introduces itself with role summary
- [ ] Employee shows thinking during tasks
- [ ] PDF download link works
- [ ] Error correction updates .md files on disk
- [ ] Workspace is readable in VS Code

---

## Timeline

| Hour | Task | Output |
|------|------|--------|
| 0–2.5 | Planning + interview (this session) | Complete plan, all requirements clarified |
| 2.5–3.5 | Build Streamlit app + interview protocol | Working interviewer chat |
| 3.5–4.5 | Build workspace generator + employee engine | Full end-to-end flow |
| 4.5–5.0 | Test Run 1 — real estate agent | Working demo |
| 5.0–5.5 | Fix issues, polish, Test Run 2 | Verified generalization |
| 5.5–6.0 | Record video, write README, push to GitHub | Final deliverables |

---

## Critical Files to Create

| File | Purpose | Priority |
|------|---------|----------|
| `app.py` | Streamlit two-chat UI | P0 |
| `interview_protocol.py` | Interview logic, Claude API, vague-answer handling | P0 |
| `workspace_generator.py` | Creates folders + .md files from interview answers | P0 |
| `employee_engine.py` | Employee chat logic, workspace reading/writing, error learning | P0 |
| `requirements.txt` | streamlit, anthropic, fpdf2 | P0 |
| `README.md` | GitHub repo documentation | P0 |
| `workspaces/` directory | Where generated role workspaces live | P0 |

P0 = must have for demo.

---

## Demo Scenario: Real Estate Agent

**Employer persona:** Small real estate broker in Miami. 5-person office. Needs help with listings, market analysis, and client follow-up emails.

**Interview highlights to capture on video:**
- "I need a real estate agent"
- Claude asking specific real estate questions (listing types, MLS, target neighborhoods)
- Claude pushing back: "You said they handle 'marketing' — what specifically? Social media posts? Flyers? Email campaigns?"
- PDF upload of a sample listing template
- Detailed summary confirmation

**Employee task for video:**
"Write a listing description for a 3-bedroom, 2-bathroom home in Coral Gables. 1,800 sq ft, renovated kitchen, pool, asking $750K."

**Expected output:** Professional PDF listing description in the broker's voice/style.
