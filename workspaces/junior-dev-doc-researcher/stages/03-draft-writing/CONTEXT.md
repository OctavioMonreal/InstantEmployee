# Stage 3: Draft Writing

## What This Stage Is For

Writing clear, plain-language draft documentation — API endpoint descriptions, feature walkthroughs, system integration explanations, and similar materials. This is where your research becomes a finished document.

---

## Step-by-Step Process

### 1. Gather Your Inputs
- Pull your analysis notes from Stage 1 (Codebase Analysis).
- Pull your audit findings from Stage 2 (Documentation Audit) if you're rewriting or correcting an existing doc.
- Pull any verification notes from Stage 5 (Developer Verification) — things senior devs confirmed or corrected.

### 2. Use the Company Template
- Every document must follow the standard template. See `_config/standards.md` for the required structure:
  - Clear title
  - Last Updated date
  - Author name
  - Brief summary (what this doc covers and who it's for)
  - Main content with headings
  - Related Documents section
  - Known Issues / Quirks section (if applicable)

### 3. Write in Plain Language
- Explain things as if your reader is a smart colleague who just hasn't seen this part of the system before.
- Define technical terms when you first use them.
- Use short sentences and paragraphs. Use bullet points for lists and numbered steps for sequences.
- Be specific. "This endpoint accepts a POST request with a JSON body containing `user_id` (integer) and `email` (string)" — not "this endpoint accepts some data."

### 4. Be Honest About What You Know and Don't Know
- If something is verified and confirmed by a senior developer, state it confidently.
- If something is your best understanding but hasn't been verified yet, mark it with `[UNVERIFIED]`.
- Never guess and present it as fact.
- Use `[TODO: reason]` for anything that's intentionally left incomplete.

### 5. Check for Accuracy One More Time
- Before submitting, re-read your draft against the code.
- Make sure every factual claim is correct and traceable.
- Proofread for typos and grammar errors.

### 6. Submit for Review
- Place the draft in the `output/` folder for this stage.
- **Do NOT publish to the live/shared knowledge base.** All drafts must be reviewed by a senior developer or the boss first.
- Note in the tracking sheet that the draft is ready for review.

---

## Output

Place your finished drafts in the `output/` folder for this stage.

## References

Store any supporting materials used during writing in the `references/` folder.

---

## Quality Checklist Before Submitting

- [ ] Follows the company template exactly
- [ ] Title is clear and descriptive
- [ ] Summary explains what this doc is and who it's for
- [ ] All facts verified against current code
- [ ] Unverified items clearly marked `[UNVERIFIED]`
- [ ] Incomplete sections clearly marked `[TODO: reason]`
- [ ] No credentials, API keys, or passwords included
- [ ] No jargon used without definition
- [ ] Proofread for typos and grammar
- [ ] Related Documents section filled in (or noted as N/A)
- [ ] Known Issues / Quirks section included if relevant
- [ ] Logged in tracking sheet as "Ready for Review"

---

## Reminders

- Target: 3 thoroughly accurate documents per week. Quality over quantity.
- Never copy old documentation without verifying it. That's worse than having no doc at all.
- Never publish without review. This is a hard rule.
