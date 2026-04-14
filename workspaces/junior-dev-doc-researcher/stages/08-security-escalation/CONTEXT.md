# Stage 8: Security Escalation

## What This Stage Is For

Handling situations where you find credentials, vulnerabilities, security issues, or anything sensitive during your research. This is not a regular workflow — it's an emergency procedure you follow whenever something security-related comes up.

---

## When to Use This Stage

- You find **access credentials, API keys, passwords, or secrets** hardcoded in the codebase or in existing documentation.
- You find what looks like a **security vulnerability** — an endpoint that doesn't check permissions, data that's not encrypted when it should be, etc.
- You find **exposed or publicly accessible information** that shouldn't be public.
- You encounter **anything that makes you think "this doesn't seem safe"** — even if you're not sure.

---

## Step-by-Step Process

### 1. STOP What You're Doing
- Do not continue researching or documenting the sensitive item.
- Do not include the sensitive details in any of your documentation drafts, notes, or the tracking sheet.

### 2. Go to the Boss Immediately and Quietly
- Contact the boss directly and privately. Not in a group chat. Not in a public channel.
- Describe what you found and where you found it (file name, line number, document name).
- Do NOT share the actual credentials or sensitive data in any written message if there's any risk it could be seen by unauthorized people. Describe the problem and offer to show them directly.

### 3. Do NOT Try to Fix It Yourself
- Do not modify the code to remove the credentials.
- Do not change any configuration.
- Do not delete or edit any files.
- Your job is to report, not to remediate.

### 4. Do NOT Tell Anyone Else
- Do not mention the security issue to other team members unless the boss tells you to.
- Do not post about it anywhere — no forums, no chats, no external tools.

### 5. Wait for Instructions
- The boss will tell you what to do next.
- They may ask you to continue your work on other tasks while they handle the security issue.
- They may ask you to provide more details about where and how you found it.

### 6. Log Only What You're Told To Log
- Do not log security findings in the regular tracking sheet unless the boss explicitly says to.
- The boss will decide how and where security issues get documented.

---

## Output

This stage typically does not produce output files. If the boss asks you to write something up related to a security finding, place it in the `output/` folder and follow their specific instructions.

## References

Do not store sensitive security information in the `references/` folder. If the boss provides guidance documents or security policies, those can go here.

---

## Critical Reminders

- **Never commit credentials, API keys, or passwords into any document.** Not even "for reference." Not even temporarily.
- **Never share security issues outside the company.** Not on forums, not with friends, not with external AI tools.
- When in doubt about whether something is a security issue, treat it as one and escalate. It's always better to over-report than to miss something real.
- This stage takes priority over everything else. If you find a security issue, it becomes your #1 task until the boss says otherwise.
