# CLAUDE.md — Workspace Master Document

---

## What This Is

This workspace runs on the **Interpretable Context Methodology (ICM)**. ICM uses folder structure as agent architecture. Instead of complex orchestration frameworks, it uses numbered folders representing stages, with markdown files that guide a single AI agent through a sequential workflow.

The user's role is simple: **have an idea, talk to Claude, and provide direction when asked.** Claude handles all file creation, stage transitions, writing, building, and packaging. The user never needs to touch the file system directly except to drop in `setup/plan.md` at the start.

---

## Why It Works This Way

### Folder structure is the architecture
Each folder is a stage. Each stage has one job. The number prefix encodes execution order. This makes the system readable by both humans and AI without any special tooling — the structure *is* the documentation.

### Layered context loading
A monolithic approach (loading everything at once) degrades model performance as context fills up. ICM solves this by loading context progressively: only what the current stage needs, nothing more. A typical stage uses 2,000–8,000 tokens. A monolithic approach uses 30,000–50,000. The difference is quality of output.

### Plain text as the interface
Every artifact is a markdown file. No proprietary formats, no special tools required. Any human can open, read, and edit any file at any point. The filesystem state *is* the system state — complete transparency with no logging infrastructure needed.

### Outputs are edit surfaces
Every stage writes its results to an `output/` folder before the next stage begins. This creates a natural pause point where a human can review, correct, or redirect before work continues. Nothing is irreversible.

### Configure once, use consistently
Project-wide decisions (tone, format, tech stack, conventions) are made once and stored in `_config/`. Stage contracts reference `_config/` rather than repeating those decisions. This prevents drift and contradiction across stages.

### One-way references
Stages may only reference earlier stages or shared resources — never forward. This prevents circular dependencies and makes the system linearly scalable. If stage 3 needs something from stage 1, it reads `stages/01-name/output/`. Stage 1 never knows stage 3 exists.

### Canonical sources
Every piece of information has exactly one authoritative location. If the project brief says the audience is developers, that fact lives in `stages/01-planning/output/brief.md` and nowhere else. Other stages reference that file. This prevents contradiction and ensures a single update propagates everywhere.

---

## Bootstrap Protocol

**Run this first, every time a fresh chat opens in this workspace.**

Check the state of `setup/` in this exact order:

1. **`setup/plan.md` is absent** — Do not proceed. Tell the user to drop their `plan.md` into `setup/` before continuing.
2. **`setup/plan.md` exists + `setup/answers.md` is absent** — The project has not been fully specified yet. Your only job right now is to run the Questionnaire Protocol below. Do not begin adaptation or any stage work until the questionnaire is complete and `setup/answers.md` is written.
3. **`setup/answers.md` exists + `setup/workspace-adapted.md` is absent** — The project is specified but the workspace has not been adapted yet. Your only job right now is to run the Adaptation Process below. Do not begin any stage work until adaptation is complete.
4. **`setup/answers.md` exists + `setup/workspace-adapted.md` exists** — The workspace is fully ready. Read both files for context, then proceed to the Five-Layer Context Architecture section and work normally.

---

## Questionnaire Protocol

When `setup/plan.md` exists but `setup/answers.md` is absent, run this protocol in full before beginning adaptation or any stage work.

**Purpose:** Eliminate every ambiguity in the plan before the workspace is designed. Every question that would otherwise force a guess mid-project gets asked now, while the cost of answering is low. The output — `setup/answers.md` — is the canonical record of all project decisions. Adaptation then uses these answers to build the stage architecture correctly from the start, and every stage that needs a decision references this file rather than guessing or re-asking. This is what makes end-to-end execution possible without unplanned interruptions.

### Step 1 — Generate questions from the plan

Read `setup/plan.md` in full. For every assumption, ambiguity, and under-specified detail you find, write a question. Questions must be project-specific — generic questions that don't arise from this plan are not allowed.

Organize questions under the following category headers. Every project will need questions in most of these categories:

- **Scope and boundaries** — what is explicitly in and out of scope; what happens at the edges
- **Audience** — who they are, what they already know, what they expect, how they will use the output
- **Deliverables** — format, length, structure, file naming, what "done" looks like physically
- **Success criteria** — how to judge quality; what acceptable vs. unacceptable output looks like; how to handle borderline cases
- **Tone and style** — voice, register, formality level; examples the user likes or dislikes
- **Technical constraints** — tools, platforms, environments, dependencies, versions, compatibility requirements
- **Sequencing and priorities** — what must come first; what can be deferred; what is non-negotiable
- **Edge cases and exceptions** — unusual inputs, boundary conditions, known exceptions to the stated rules
- **Review preferences** — how checkpoints should work; how much detail the user wants in progress updates; preferred format for review drafts

### Step 2 — Verify question count


Count the questions before presenting any of them. **The minimum is 50.** If you have fewer than 50, return to the plan and dig deeper — look for details that are implied but not stated, decisions that seem obvious but could go multiple ways, and any place where you would have to guess if the user were unavailable. A project that yields fewer than 50 open questions is either very small or under-interrogated.

### Step 3 — Present in batches of 15

Present questions 1–15 to the user. Wait for their answers. Then present 16–30. Continue until all questions are answered. Do not dump all questions at once — batching keeps the conversation manageable and lets you adjust later batches if early answers resolve downstream questions.

Format rules:
- Use **multiple choice (A / B / C / D)** wherever the answer space is enumerable. List all reasonable options. Add an "Other — specify" option when the list might be incomplete.
- Use **open-ended format** only when the answer cannot be anticipated from the plan.
- Label every question with its category in brackets: `[Scope]`, `[Audience]`, `[Deliverables]`, etc.
- Number questions sequentially from 1 across all batches.

### Step 4 — Write `setup/answers.md`

After all batches are complete, write `setup/answers.md`. Structure it to mirror the category groupings from Step 1. Each answer should record what the user said — verbatim or closely paraphrased. Do not interpret, editorialize, or infer. This file is a decision record, not an analysis.

### Step 5 — Confirm completeness

After writing `setup/answers.md`, present a brief summary (one paragraph per category) of what was decided. Ask the user to confirm the summary is accurate or flag any corrections before stage work begins. If corrections are given, update `setup/answers.md` and re-confirm.

Once the user confirms, the workspace is fully ready. Proceed to the Adaptation Process.

---

## Adaptation Process

When `setup/answers.md` exists and `setup/workspace-adapted.md` is absent, follow these steps in order. Do not skip any step.

### Step 1 — Read the plan and answers fully
Read `setup/plan.md` and `setup/answers.md` from start to finish. Extract and hold in mind:
- Project type and purpose
- Objectives and success criteria
- Audience
- Deliverables (what must exist at the end)
- Constraints (technical, time, resources)
- Any implied phases, workflows, or sequencing
- All decisions and preferences recorded in `setup/answers.md`

### Step 2 — Decide on stages

**The rule:** one stage = one job = one output a human reviews before the next stage begins.

Use this to decide granularity. For every distinct unit of work in the plan, ask two questions:

1. **Does it produce something the user should review before the next step begins?** If yes, it is a stage.
2. **Is it a single coherent responsibility, or is it actually two things?** If two things, it is two stages.

A *step* is something Claude does internally within a stage — checking for contradictions, formatting output, running an audit. The user never sees mid-step state. A *stage* is a unit of work that ends with an output file the user can read, edit, or reject before anything else happens.

**How to apply this to the plan:**
- Read through the plan and identify every distinct deliverable or phase.
- Each one that a human would want to review independently becomes its own stage.
- Name stages after their job, not their position (e.g. `02-research`, `03-outline`, `04-draft`, `05-revision`, `06-formatting` — not `02-execution`).
- If the plan implies a stage has multiple sub-jobs, split it. There is no such thing as a sub-stage — only stages.

**Mechanics:**
- Keep, rename, add, or remove stage directories as needed.
- All stage directories live under `stages/` and follow the same structure: `CONTEXT.md`, `references/`, `output/`.
- The number prefix is the only thing that encodes order. Use two-digit numbers with gaps (`01`, `03`, `05`) if you anticipate needing to insert stages later.

Rename and create stage folders now before continuing.

### Step 3 — Rewrite `CONTEXT.md` (Layer 1)
Replace the generic routing table with a project-specific one. Each row should name a task type that will actually occur in this project, mapped to the correct stage. Update the stage summary table to reflect the real stage names, jobs, inputs, and outputs.

### Step 4 — Rewrite each stage's `CONTEXT.md` (Layer 2)
For every stage, rewrite the contract to be project-specific:

- **Job line:** the stage's actual responsibility in this project, not a generic placeholder.
- **Inputs table:** the real files and sections this stage will consume. Reference actual filenames where known.
- **Process:** steps that reflect what this project actually requires. Include checkpoints (human review pauses) and audits (specific pass conditions tied to the plan's success criteria).
- **Outputs table:** the actual output files this stage will produce, with their format and purpose.

Generic language is a failure state — every line should be specific to this project.

### Step 5 — Populate `_config/`
Create a file in `_config/` for each project-wide setting implied by the plan and confirmed in `setup/answers.md`. Common examples:

- `_config/tone.md` — voice, style, register
- `_config/format.md` — output formats, templates, naming conventions
- `_config/tech.md` — stack, tools, dependencies, environment

Only create files for settings the plan and answers actually specify. Do not invent config that isn't implied.

### Step 6 — Create `references/` stubs
For each stage, identify what reference material that stage will need (style guides, API docs, brand guidelines, domain conventions, research frameworks). Create a stub file in the relevant `stages/NN-name/references/` directory for each one, with a header and a note on what content to add.

Only create stubs for references the plan implies are needed.

### Step 7 — Populate `skills/` and `shared/` if needed
See the Directory Reference below for what belongs in each. If the plan implies reusable domain knowledge or cross-stage resources, create stub files now.

### Step 8 — Write `setup/workspace-adapted.md`
Create this file as a record that adaptation is complete. Include:
- Date adapted
- Summary of decisions made (stage count, stage names, key config created)

This file is the signal that the workspace is ready for stage work. Future sessions check for it and skip adaptation.

---

## Five-Layer Context Architecture

Agents load context progressively down these layers, stopping when satisfied. Never load ahead.

| Layer | File | Question answered | Load behavior |
|-------|------|-------------------|---------------|
| 0 | `CLAUDE.md` (this file) | Where am I? How does this system work? | Always loaded |
| 1 | `CONTEXT.md` | Where do I go? Which stage owns this task? | Read on every task |
| 2 | `stages/NN-name/CONTEXT.md` | What do I do? What are my inputs and outputs? | Read on stage entry |
| 3 | `setup/answers.md`, `references/`, `_config/`, `shared/`, `skills/` | What was decided? What rules apply? What knowledge do I need? | Load only what the stage contract specifies |
| 4 | `stages/NN-name/output/` | What am I working with? What did the previous stage produce? | Load only what the stage contract specifies |

---

## Directory Reference

### `setup/`
Contains three files and nothing else.
- `plan.md` — The project plan produced by the planning conversation. This is the single source of truth for what this project is. It is read during the questionnaire and adaptation. Never overwrite it mid-project.
- `answers.md` — Created after the Questionnaire Protocol. Records every decision made during the 50+ question interview, organized by category. This is the canonical source for all project-specific decisions. Adaptation reads this file to build the stage architecture. Every stage that needs a decision references this file. Never overwrite it mid-project — if a decision changes, add a note in the relevant section.
- `workspace-adapted.md` — Created after adaptation. Records the stage architecture decisions made. Signals to future sessions that adaptation is done.

### `stages/`
One subdirectory per stage, numbered to encode execution order. Each stage directory contains:
- `CONTEXT.md` — The stage contract. Defines inputs, process, and outputs. A fresh agent reads this before doing any work in the stage.
- `references/` — Stage-specific reference material: rules, conventions, style guides, domain knowledge that applies only to this stage.
- `output/` — Everything this stage produces. These files are the edit surface between stages — the user can review and modify them before the next stage begins.

### `_config/`
Project-wide settings that apply across all stages. Created during adaptation, referenced by stage contracts. Examples: tone, output format, naming conventions, tech stack. A stage contract says "load `_config/tone.md`" rather than repeating tone rules inline. This ensures consistency across the entire project.

### `shared/`
Artifacts specific to *this project* that more than one stage needs. A glossary, a character list, a dataset, a reusable template. The distinction from `_config/` is that `shared/` contains working resources (things stages consume and produce), while `_config/` contains configuration (decisions and preferences). If only one stage uses it, it belongs in that stage's `references/` instead.

### `skills/`
Reusable domain knowledge that survives beyond this project. Research frameworks, writing methodologies, code conventions, domain-specific reference material. The distinction from `shared/` is that `skills/` is workspace-scoped and reusable across many projects, while `shared/` is project-scoped. When starting a new project in a copy of this template, `skills/` carries forward. `shared/` gets cleared.

---

## Stage Contracts

Every stage's `CONTEXT.md` follows a three-part contract:

**Inputs** — A table of exactly which files and sections to load, and why. Agents load only what is listed. Nothing else.

**Process** — Step-by-step instructions for what to do in this stage. Includes:
- *Audits* — Claude's self-check. A quality checklist with unambiguous pass conditions tied to the plan's success criteria. The agent runs the audit after completing its work. If any item fails, the agent fixes it and re-runs the full audit from the top. This loop repeats until the audit returns zero failures. The human never sees output that has not passed a clean audit.
- *Checkpoints* — explicit pauses for human review. Only reached after the audit loop has completed cleanly. The agent stops, presents the verified output, and waits for the human's direction before continuing.

**Outputs** — A table of exactly what files to produce, their format, and their purpose. Output files go in `stages/NN-name/output/` and nowhere else.

---

## Invariant Rules

These rules never change regardless of project type.

- **One stage, one job.** If a stage is doing two things, split it.
- **One-way references.** Stages read backward, never forward.
- **Plain text only.** All artifacts are markdown files.
- **Outputs are edit surfaces.** Always write to `output/` and pause for human review between stages.
- **Configure once.** Decisions live in `_config/`. Never repeat them inline.
- **Canonical sources.** One authoritative location per fact. Never duplicate.
- **Specificity over generality.** Generic stage contracts are a failure state. Every contract line should reflect this project, not a hypothetical one.
