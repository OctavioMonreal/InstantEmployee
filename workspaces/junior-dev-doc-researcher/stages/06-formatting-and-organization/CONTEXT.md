# Stage 6: Formatting and Organization

## What This Stage Is For

Making sure all documentation is consistently formatted using company templates, properly organized, and easy for anyone on the team to find and search.

---

## Step-by-Step Process

### 1. Apply the Company Template
- Every document must follow the standard structure defined in `_config/standards.md`:
  - Clear title
  - Last Updated date
  - Author name
  - Brief summary (what it covers and who it's for)
  - Main content with proper headings
  - Related Documents section
  - Known Issues / Quirks section (if applicable)
- No exceptions. No "I'll fix the formatting later." Do it right the first time.

### 2. Check Heading Structure
- Use consistent heading levels. H1 for the document title, H2 for major sections, H3 for subsections.
- Don't skip levels (e.g., don't go from H1 straight to H3).

### 3. Format Code References Properly
- Use backticks or code blocks for:
  - Function names: `getUserById()`
  - File paths: `/src/api/users.js`
  - Variable names: `maxRetries`
  - Endpoint URLs: `/api/v2/users`
  - Commands: `npm install`

### 4. Check for Duplicates
- Before filing a new document, search existing docs to make sure you're not creating a duplicate.
- If you find overlapping content, consolidate or cross-reference — don't create two documents that say the same thing.

### 5. Organize by Logical Categories
- Documents should be grouped in a way that makes sense for the team — by feature area, by system component, by workflow, etc.
- Follow whatever organizational structure the team has established. If none exists, propose one to the boss before implementing it.

### 6. Make Documents Searchable
- Use clear, descriptive titles. "User Authentication API" not "Auth Stuff."
- Include relevant keywords in the summary section.
- Use descriptive headings within the document so someone scanning can find what they need quickly.

### 7. Handle Outdated Documents
- Never delete old documentation. Archive it.
- Mark archived documents clearly: add "[ARCHIVED]" to the title and a note at the top explaining why it was archived and where the current version lives.

### 8. Final Consistency Check
- Before marking a document as formatted, check:
  - Does it match the template exactly?
  - Are all dates current?
  - Is the author name correct?
  - Are all cross-references and links valid?
  - Is the document in the right location?

---

## Output

Place formatted and organized documents in the `output/` folder for this stage.

## References

Store any template files or organizational guides in the `references/` folder.

---

## Reminders

- Inconsistent or messy formatting is explicitly listed as unacceptable work. Take this seriously.
- When in doubt about where a document should live or how it should be categorized, ask the boss.
- Before recommending changes to the documentation tools or organizational process, get approval from the boss first.
