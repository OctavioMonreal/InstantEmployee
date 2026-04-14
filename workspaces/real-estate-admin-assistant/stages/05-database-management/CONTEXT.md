# Stage 05: Database Management — Lead Tracker & Property Database

## When This Happens
- Ongoing throughout the day as leads come in and statuses change
- Formally during the afternoon "housekeeping" phase
- During the Daily Wrap-Up (5:00–6:00 PM) for final accuracy checks

---

## The Lead Tracker (Google Sheets)

### Purpose
This is the "active" sheet you work in most of the day. Every row represents a person who reached out to the brokerage.

### Required Fields for Every Entry

| Column | What Goes Here | Notes |
|--------|---------------|-------|
| Date Received | The date the inquiry hit our inbox | Use the date they first contacted us, not when you responded |
| Source | Which portal or channel | Zonaprop, Argenprop, ML, Email, or WhatsApp |
| Lead Name | Full name | |
| Contact — Phone | Phone number | WhatsApp number is critical — this is how 90% of communication happens |
| Contact — Email | Email address | |
| Property of Interest | The address of the listing they asked about | |
| Status | Current state of the lead | Use the dropdown: **New / Responded / Tour Booked / No Reply / Dead** |
| Last Action Date | When we last sent them a message | Update this every time you contact them |
| Notes | Any specific detail | "Has a dog," "Needs to move by next month," "Prefers ground floor," etc. |

### Status Definitions

| Status | Meaning | When to Use |
|--------|---------|-------------|
| **New** | Just came in, hasn't been responded to yet | Default for fresh inquiries. This should never stay for more than 60 minutes during business hours. |
| **Responded** | We've sent the initial template response | After the first response is sent |
| **Tour Booked** | A showing has been scheduled | After the lead confirms a tour time |
| **No Reply** | We sent the 24-hour follow-up, still no response | After sending the follow-up nudge |
| **Dead** | No response after two contact attempts | 24 hours after the follow-up with no reply. Stop all communication. |

### Important Rules
- **Every single lead must be logged** — no exceptions, even if they seem like a time-waster
- **Update the Last Action Date every time** you contact or interact with a lead
- **Never leave a "New" lead sitting for more than 60 minutes** during business hours — if the broker checks the tracker and sees a "New" lead from two days ago, that's a major problem
- **"Zombie" leads:** If a Dead lead resurfaces, change status back to "Responded" and proceed normally

---

## The Property & Contract Database (Google Sheets)

### Purpose
This is the master inventory — less about people and more about the "product." It's designed so that you can handle 90% of coordination without needing to ask the broker "What's the status of X?" or "Who owns Y?"

### Required Fields for Every Entry

| Column | What Goes Here | Notes |
|--------|---------------|-------|
| Internal ID | Short code for the property | Format: [NEIGHBORHOOD ABBREVIATION]-[NUMBER], e.g., PAL-205 |
| Full Address | Complete address | Including apartment number and floor |
| Owner Details | Name and phone number of the landlord/seller | **NEVER share this with anyone outside the firm** |
| Key Location | Where the physical keys are | "At the office," "With the doorman," or "Pick up from owner" — crucial for scheduling |
| Current Price | The advertised price | **Must match the portals exactly** — if you update the price on portals, update it here too |
| Status | Current state of the property | **Active / Reserved / Sold / Rented** — only change when the broker instructs via WhatsApp |
| Documentation Link | Direct link to Google Drive folder | Contains high-res photos and signed listing agreement |

### Important Rules
- **The Current Price must always match what's on the portals** — if there's a discrepancy, that's a Red Zone error
- **Status changes only come from the broker** — never assume a property is off the market
- **Owner Details are confidential** — never share with leads or anyone outside the firm
- **Keep the Documentation Link accurate** — if files are moved or reorganized, update the link

---

## Daily Database Maintenance Routine

### During the Day (Ongoing)
- Log every new lead immediately after responding
- Update statuses as they change (Responded → Tour Booked, etc.)
- Update Last Action Date after every contact

### During the Afternoon "Housekeeping" Phase
- Review the Lead Tracker for any gaps or inconsistencies:
  - Are there any leads missing contact info?
  - Are all statuses current?
  - Are Last Action Dates accurate?
- Review the Property & Contract Database:
  - Do all prices match what's on the portals?
  - Are all statuses correct?
  - Are Documentation Links still working?

### During the Daily Wrap-Up (5:00–6:00 PM)
- Do a final scan of both sheets
- Ensure everything is accurate before sending the daily summary to the broker
- File any digital copies of signed contracts to the appropriate Google Drive folders

---

## Common Mistakes to Avoid
- Forgetting to log a lead — every single inquiry gets a row in the tracker
- Leaving a lead status as "New" for hours — this signals a missed lead
- Not updating the Last Action Date — the broker uses this to gauge activity
- Changing a property status without the broker's explicit instruction
- Having a price in the database that doesn't match what's on the portals
- Sharing owner contact information with anyone outside the firm
- Leaving Documentation Links broken or outdated
