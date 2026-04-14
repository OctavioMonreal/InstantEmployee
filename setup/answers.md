# InstantEmployee — Interview Answers

Compiled from the planning interview conducted 2026-04-14.

---

## Scope and Boundaries

**What is InstantEmployee?**
A system where Claude interviews a business owner about ANY role, generates a complete workspace (folders + markdown files on disk), and then executes tasks as that employee. The chat UI is the friendly face. The brain lives in the file system.

**What is in scope for the hackathon demo?**
- Two-chat Streamlit UI (interviewer + employee)
- Full interview protocol with vague-answer handling
- Workspace generation on disk (folders + markdown)
- Employee task execution with learning from mistakes
- PDF upload (documents for the role) and PDF output (deliverables)
- Pre-installed MCP servers for the real estate demo
- 2-minute video with text captions
- GitHub repo with README

**What is out of scope?**
- Automatic MCP server discovery and installation (pre-install for demo)
- Persistence between browser sessions
- Multiple file format support (PDF only for demo)
- Beautiful/polished UI (functional and intuitive is enough)
- The employer never sees the file system

---

## Audience

**End user:** Non-technical business owners who are scared of IDEs, have no idea what coding is, but know they want to use AI.

**Hackathon judges:** Anthropic / AI-focused. One judge specifically said bridging the gap between AI and non-technical users would be valued.

**Key insight:** People know how to train employees. They don't know how to configure AI. Frame everything as hiring and training a person.

---

## Deliverables

**Hackathon submission:**
- 2-minute video (screen recording + text captions, no voiceover)
- GitHub repository

**Demo scenario:** Real estate agent for a small broker in Miami.

**Video structure:**
- 0:00-0:15 — Hook: "Everyone's building AI agents... but the people who need AI can't code"
- 0:15-0:25 — Thesis: "What if the only thing needed was a conversation?"
- 0:25-0:45 — Interview fast-forward showing depth
- 0:45-1:05 — VS Code showing workspace being created
- 1:05-1:45 — Employee working, delivering a real task
- 1:45-2:00 — Close: "Describe the role. Get the employee."

---

## Success Criteria

**Interview quality is the core product.** If the interview is bad, nothing else matters.

**The employee must:**
- Introduce itself with a role summary
- Show its thinking and work process
- Deliver output as downloadable PDF
- Learn from mistakes by updating its own instructions
- Ask for help when stuck (brief situation, present options, save decision)
- Write process documentation on first task execution
- Never make the same mistake twice

**The system must:**
- Create a real folder/markdown workspace on disk
- Be readable in VS Code (for the video)
- Work end-to-end: interview → workspace → employee → task → deliverable

---

## Tone and Style

**Interviewer chat:**
- Blue/calm color scheme
- WhatsApp-style bubbles
- Friendly, patient, thorough
- Opening message explains the process, asks for patience, frames it like training a person

**Employee chat:**
- Green/warm color scheme
- Same layout, clearly labeled as the employee
- Professional but approachable
- Transparent about its thinking process

**Overall UI:**
- Friendly and familiar for non-tech users (WhatsApp/iMessage vibes)
- Rounded bubbles, light backgrounds
- No technical jargon anywhere
- PDF upload button always visible in interviewer
- Download links for deliverables in employee chat

---

## Technical Constraints

**Stack:**
- Python + Streamlit (fastest to prototype)
- Claude API with Opus 4.6 model
- fpdf2 for PDF generation
- Pre-installed MCP servers for demo (web search, file system, PDF generation)

**Single session:** No persistence between browser refreshes.

**PDF only:** Document upload and output limited to PDF for the demo.

**The chat is just the face:** All intelligence comes from Claude reading the workspace markdown files on disk. The Streamlit app only passes messages.

---

## Sequencing and Priorities

**Build order:**
1. Streamlit app shell + interviewer chat (hour 2.5-3.5)
2. Workspace generator + employee engine (hour 3.5-4.5)
3. Testing with real estate scenario (hour 4.5-5.0)
4. Polish + second test run (hour 5.0-5.5)
5. Record video + README + GitHub push (hour 5.5-6.0)

**Non-negotiable:**
- Interview must be one question at a time
- Interview must push back on vague answers (3 attempts, then option to skip with warning)
- Workspace must be real files on disk
- Employee must learn from mistakes

---

## Edge Cases and Exceptions

**Vague answers:** 3 follow-up attempts max. After 3, offer option to skip with warning: "I'll do my best but might make mistakes here." Client can also choose to keep answering.

**Getting stuck:** Employee briefs the employer, presents options, saves the decision to the correct .md file.

**Extended thinking:** If Claude reasons through something complex, write an .md file documenting the solution so it never has to think that hard again.

**PDF during employee chat:** Ask "Is this for this specific task, or something I'll need for any task?" Save to task-specific or role-wide references accordingly.

**Error correction:** Employee asks specifically what's wrong and what the expected output is. Fixes work, updates instructions, records mistake. The workspace becomes a living, improving training manual.

---

## Review Preferences

**Transition between chats:** Button appears after interview confirmation: "Your employee is ready. Start working." Switches view within the same page.

**Employee output:** Delivered directly, no approval step before finalizing (keeps demo snappy).

**Interview ending sequence:**
1. Last question asks employer to upload PDF documents
2. "Is there anything important I didn't ask about?"
3. Detailed summary of everything learned
4. Employer confirms or corrects
5. Button appears to meet the employee
