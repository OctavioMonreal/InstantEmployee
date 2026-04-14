# Stage 2: Documentation Audit

## What This Stage Is For

Comparing existing documentation against the actual code to find gaps, errors, and outdated information. Every finding gets flagged in the shared tracking sheet.

---

## Step-by-Step Process

### 1. Identify the Documentation to Audit
- Work through the existing docs systematically — don't jump around randomly.
- Check the tracking sheet to see what's already been audited and what hasn't.

### 2. Read the Existing Document Thoroughly
- Understand what the document claims about the system, feature, or process.
- Note the "Last Updated" date if there is one. Older docs are more likely to be outdated.

### 3. Compare Each Claim Against the Current Code
- For every factual statement in the document — "this function does X," "this endpoint accepts Y," "this process works by Z" — verify it against the actual code.
- Use your codebase analysis notes from Stage 1 if available.
- Check version numbers, parameter names, data formats, workflows, and dependencies.

### 4. Classify What You Find

For each issue, categorize it:

| Category | Meaning | Example |
|---|---|---|
| **Outdated** | Was once true but the code has changed. | Doc says v2.1, code is v3.0. |
| **Incorrect** | Was probably never right, or is misleading. | Doc says endpoint returns XML, it returns JSON. |
| **Missing** | Something important in the code has no documentation at all. | A whole module with zero docs. |
| **Incomplete** | Doc exists but leaves out important details. | Describes inputs but not error handling. |
| **Duplicate** | Same information exists in multiple places (risk of inconsistency). | Two different docs explain the same API. |
| **Unclear** | Doc exists but is confusing or ambiguous. | Uses internal jargon with no definitions. |

### 5. Log Every Finding in the Tracking Sheet
- For each issue: document name, issue category, specific description of the problem, date found.
- Don't skip small things. A wrong version number matters.

### 6. Do NOT Delete Anything
- Never delete outdated documentation. Mark it for archiving.
- The team may need to reference old docs later.

---

## Output

Place your audit summaries and finding reports in the `output/` folder for this stage.

## References

Store copies or links to the documents you audited in the `references/` folder for this stage.

---

## Reminders

- Never assume the documentation is right. The code is the source of truth.
- If you're not sure whether something in the docs is wrong or you just don't understand the code yet, mark it as `[NEEDS VERIFICATION]` and bring it to a senior developer check-in (Stage 5).
- Audit work directly feeds into Stage 3 (Draft Writing), where you'll create corrected or new documentation.
