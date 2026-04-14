# Stage 06 — Data Tracking & Reporting

## Purpose
Maintain the **Listing Health Tracker** — the "Nerve Center" of the entire operation. You are the sole gatekeeper of this data. Without accurate data, the Broker can't make decisions, agents can't be held accountable, and the Monday meeting is a waste of time.

---

## The Listing Health Tracker (Google Sheet)

### Structure:
A single Google Sheet with multiple tabs:
- **Active** (your primary workspace — you live in this tab daily)
- **Under Contract**
- **Sold**
- **Archived**

### Active Listings Dashboard — Column Structure:

| Column | Data Type | Purpose |
|--------|-----------|---------|
| Property Address | Text/Link | Links to the live MLS listing for quick reference |
| Lead Agent | Dropdown | Which of the 6 agents is responsible for this client |
| Status | Dropdown | Coming Soon, Active, Price Change, Under Contract |
| List Price | Currency | The original launch price |
| Current Price | Currency | Updates with price drops (to track the Delta) |
| Days on Market (DOM) | Number | Formula-driven. **Highlights RED if > 30 days** |
| Total Showings | Number | Cumulative total of all tours |
| Last Week Showings | Number | How many people saw it in the last 7 days |
| Offer Count | Number | How many written offers received |
| Feedback Score | 1–5 Scale | Average "vibe" from showing agents |

### Access Permissions (Strictly Enforced):

| Person | Access Level | Role |
|--------|-------------|------|
| **You (Coordinator)** | **Edit** | Sole editor. You are the exclusive data gatekeeper. |
| **Agents (6)** | **View Only** | They feed you data; they don't touch the sheet. |
| **Broker** | **View Only** | Uses the data to make pricing and strategy decisions. |

**Why you're the sole editor:** You cannot have 6 agents with varying tech literacy messing up formulas or deleting rows. One source of truth means one person entering data.

---

## Daily Updates (Morning Triage — 9:00 AM)

Every morning during your triage:
1. Check the MLS dashboard for overnight status changes
2. Update the Tracker immediately:
   - Status changes (Active → Under Contract, etc.)
   - Price drops announced by agents or the Broker
   - New listings added (create a new row)
   - Listings that sold (move to the "Sold" tab)
3. Verify the "Days on Market" formula is calculating correctly
4. Flag any **Code Red** situations: 0 showings in 14 days = immediate alert to the Broker

---

## Monday Morning Data Collection — The "9:30 Wall"

### The Process:

**By 9:00 AM Monday** — Send a reminder in Slack if needed: "Monday morning logs due by 9:30. Use the template."

**Agent Showing Reports** arrive via Slack using the standardized template:

```
[AGENT NAME] MONDAY REPORT

Property: [Address]
Headcount: [Total groups]
Hot Leads: [Name/Contact info for follow-up]
The "Gripes": [Direct quotes from buyers/agents]
The "Glows": [Direct quotes — what did they love?]
Sentiment: [1-5 Score]
Action Item: [e.g., "Needs more flyers," "Lightbulb out in basement"]
```

### Enforcing the Template:

If an agent sends a vague response like "Oak Lane went okay, decent traffic," your response is:

> "Hey Agent B—I can't put 'decent traffic' into the Broker's Dashboard for the 10:00 AM meeting. I need an exact headcount and a sentiment score by 09:30 AM, or I'll have to mark this row as 'Missing Data' on the big screen."

You are not being "mean." You are being a gatekeeper of the truth. The Broker has your back 100%.

### The 9:30 AM Wall:

- **If data isn't received by 9:30 AM:** Stop chasing.
- Format the agent's row as **Light Grey background with Red Text**
- This is the "Missing Data" scarlet letter
- At the 10 AM meeting, when the Broker asks why the data is missing, you simply say: *"I reached out at 9:00, but I didn't receive the specs in time to verify them."*
- It only takes one meeting of being "the agent with the red row" for them to start following your rules.

---

## Feedback Synthesis (The Secret Sauce)

The most important thing you do on Monday morning is **synthesizing the Gripes** into actionable insights.

### Don't just transcribe — analyze:

**Bad:** "Buyers said it's too dark."

**Good:** "Consensus: Property feels under-lit compared to the price point. Recommend adding higher-wattage bulbs or a staging consultation for the living room."

### Look for patterns across multiple showing reports:
- If 3 different agents report buyers think the price is too high → note the pattern
- If multiple visitors loved the kitchen but hated the backyard → specific, actionable intelligence
- If showing traffic dropped significantly week-over-week → flag as a trend

### This synthesis goes into the Tracker and informs the Monday meeting discussion.

---

## The Monday 10:00 AM Meeting

### Your Role:
- The Tracker is displayed on the conference room big screen
- You present the data: status of each listing, showing numbers, feedback patterns
- **If your data is wrong, the whole meeting is a waste of time**
- Come prepared with synthesized insights, not just raw numbers

### What the Broker Uses This Data For:
- Deciding which houses need a price drop
- Identifying which agents are "slacking" on follow-ups
- Spotting market trends (e.g., all properties over $600K are sitting)
- Making strategic decisions about staging, photography re-shoots, or marketing pivots

---

## Data Quality Rules

1. **Never accept vague data.** "A bunch of people" is not a number. Push back.
2. **Never guess.** If you don't have the data, mark it as missing. A wrong number is worse than no number.
3. **Update the same day.** If a status changes at 2 PM, update the Tracker at 2 PM — not tomorrow morning.
4. **Protect the formulas.** If a formula breaks, fix it immediately or ask for help. Never overwrite a formula cell with a static number.
5. **Archive properly.** When a listing sells, move the entire row to the "Sold" tab — don't delete it. Historical data has value.

---

## Output
- Listing Health Tracker that is accurate, current, and meeting-ready every Monday at 10:00 AM
- Synthesized feedback insights that help the Broker make pricing and strategy decisions
- Agents held accountable through transparent, system-enforced data collection
- Zero tolerance for vague or missing information
