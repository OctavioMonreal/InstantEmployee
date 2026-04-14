# Task Routing Table

Use this table to figure out which stage instructions to follow based on what you're doing.

| Task Type | Stage | Description |
|---|---|---|
| Reading code and figuring out how something works | `stages/01-codebase-analysis/` | Analyzing functions, modules, and features in the codebase to understand current behavior. |
| Comparing old docs against actual code | `stages/02-documentation-audit/` | Finding gaps, errors, and outdated information in existing documentation. |
| Writing new documentation from scratch | `stages/03-draft-writing/` | Creating clear, plain-language documentation for endpoints, features, integrations, etc. |
| Researching third-party tools and libraries | `stages/04-external-research/` | Documenting external dependencies — versions, usage, quirks, limitations. |
| Verifying understanding with senior developers | `stages/05-developer-verification/` | Preparing for and conducting check-ins with senior devs to confirm accuracy. |
| Organizing and formatting documentation | `stages/06-formatting-and-organization/` | Applying templates, structuring docs consistently, ensuring searchability. |
| Maintaining the changelog and tracking sheet | `stages/07-changelog-and-tracking/` | Logging all changes, new documents, and task progress. |
| Handling security concerns or sensitive findings | `stages/08-security-escalation/` | What to do when you find credentials, vulnerabilities, or anything security-related. |

---

## How to Use This Table

1. Identify what task you're about to do.
2. Find the matching row above.
3. Go to that stage folder and read the `CONTEXT.md` file inside it for step-by-step instructions.
4. Place your work output in the `output/` folder inside that stage.
5. Use the `references/` folder inside that stage for any supporting materials you collect along the way.
6. If something goes wrong or you make a mistake that needs to be logged, use the root `errors/` directory.
