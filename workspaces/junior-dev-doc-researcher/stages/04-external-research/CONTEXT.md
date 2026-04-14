# Stage 4: External Research

## What This Stage Is For

Researching third-party tools and libraries the team uses — APIs, open-source packages, external services — and documenting their current versions, what the team uses them for, and any known quirks or limitations.

---

## Step-by-Step Process

### 1. Identify the External Dependency
- Check the codebase for dependency files (package.json, requirements.txt, Gemfile, etc.) or configuration files that reference external services.
- Check the tracking sheet for dependencies already assigned to you.

### 2. Document the Basics
For each external dependency, capture:
- **Name** — the exact name of the library, API, or tool.
- **Current version in use** — what version is actually installed or referenced in the codebase right now.
- **Latest available version** — what's the newest version available? Are we behind?
- **What we use it for** — the specific purpose this dependency serves in our system. Be concrete.
- **Where it's used** — which modules, features, or files depend on it.
- **Official documentation link** — where to find the vendor's or maintainer's docs.

### 3. Research Known Quirks and Limitations
- Check the dependency's changelog, issue tracker, or community forums for:
  - Known bugs in the version we use
  - Deprecation warnings
  - Breaking changes between our version and newer versions
  - Performance limitations
  - Compatibility issues
- Note anything that could affect our system.

### 4. Note Any Configuration or Setup Details
- How is this dependency configured in our system?
- Are there environment variables, config files, or setup steps required?
- **NEVER include actual credentials, API keys, or passwords.** If you encounter them, escalate to the boss immediately (see Stage 8).

### 5. Write It Up
- Use the standard company template (see `_config/standards.md`).
- Include all the information from steps 2–4.
- Mark anything you couldn't verify with `[UNVERIFIED]`.

### 6. Log and Submit
- Log the task in the tracking sheet.
- Place the draft in `output/` for review.
- Do NOT publish without review.

---

## Output

Place your external dependency documentation drafts in the `output/` folder for this stage.

## References

Store any supporting materials — screenshots of version pages, links to changelogs, notes from research — in the `references/` folder.

---

## Reminders

- **Never reach out to a client or external vendor for information without approval from the boss.** If you need information you can't find publicly, ask the boss first.
- Never share internal code or system details on external forums or with third parties while researching.
- If you find that a dependency has a serious security vulnerability, escalate immediately (see Stage 8).
