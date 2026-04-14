# Stage 1: Codebase Analysis

## What This Stage Is For

Reading through sections of the company's codebase to figure out what specific functions, modules, or features actually do — based on what the code does RIGHT NOW, not what old notes or comments say.

---

## Step-by-Step Process

### 1. Get Your Assignment
- Check with the boss or the tracking sheet to know which section of the codebase you're focusing on.
- If you don't have a specific assignment, check your priority list. Do NOT start documenting a completely new area without approval.

### 2. Open the Code and Read It Carefully
- Start with the entry point — the main file, the primary function, or the top-level module.
- Read the actual logic, not just the comments. Comments can be outdated. The code is the truth.
- Trace the flow: what calls what, what data goes in, what comes out, what happens in between.

### 3. Take Notes As You Go
- Write down what each function or section does in your own words.
- Note any inputs (parameters, data sources) and outputs (return values, side effects).
- Note any dependencies — other modules, external libraries, APIs, or databases this code interacts with.
- Note anything confusing, surprising, or that seems like it might be a bug.

### 4. Cross-Reference with Existing Documentation
- Check if there's already documentation for this section.
- If there is, note where the existing docs match the code and where they don't.
- Flag discrepancies in the tracking sheet (this feeds into Stage 2: Documentation Audit).

### 5. Mark What You're Unsure About
- If something is unclear, mark it with `[UNVERIFIED: brief description of what's unclear]`.
- Prepare specific questions for your senior developer check-in (Stage 5).
- Never guess and write it as fact.

### 6. Log Your Work
- Record in the tracking sheet: which section you analyzed, the date, what you found, and what's still open.

---

## Output

Place your analysis notes in the `output/` folder for this stage. These notes are your raw material — they'll be used to write formal documentation in Stage 3.

## References

Store any supporting materials (screenshots, code snippets you're referencing, links to relevant files) in the `references/` folder for this stage.

---

## Reminders

- You are READING the code, not changing it. Never modify the codebase.
- If you find what looks like a bug, report it — don't fix it.
- If you find credentials, API keys, or passwords in the code, stop and escalate to the boss immediately and quietly (see Stage 8).
