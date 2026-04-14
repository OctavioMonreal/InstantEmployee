# Stage 02: Listing Maintenance & Status Updates

## When This Happens
- The broker instructs a price change via WhatsApp
- The broker instructs a status change (Reserved, Sold, Rented) via WhatsApp
- During your morning listing check, you notice something needs updating
- A "Pending" indicator needs to be added to the website

**Key Rule:** You NEVER change a property's status on your own. Status changes only happen when the broker sends a clear message like "PAL-205 is Reserved" or "The apartment on Juramento is Sold."

---

## Price Changes

### When the Broker Instructs a Price Change

**Step 1:** Confirm you understand the instruction. If the broker texts "Drop PAL-205 to $145,000," and you're not sure about the currency, ask before making any changes.

**Step 2:** Log into Tokko Broker and update the price.
- **CRITICAL:** Verify the currency toggle shows the correct currency (USD or ARS) before saving.

**Step 3:** Verify the price updated correctly on all three portals:
- [ ] Zonaprop — price and currency correct
- [ ] Argenprop — price and currency correct
- [ ] Mercado Libre — price and currency correct

**Step 4:** Update the "Current Price" field in the Property & Contract Database (Google Sheets) to match exactly.

**Step 5:** Note the change in your daily wrap-up summary.

---

## Status Changes

### Status: "Reserved" (Reservado)

**Trigger:** The broker sends a WhatsApp message saying a property is reserved.

**The 30-Minute Rule:** Once the broker gives the word, this is a Top Priority task — on par with responding to new leads. Act within 30 minutes.

**Step 1:** Log into Tokko Broker and change the listing status to "Reserved."
- **Do NOT take the listing down.** A "Reserved" status is actually a marketing tool — it shows browsers that the brokerage is active and moves properties.

**Step 2:** Verify the status updated on all three portals:
- [ ] Zonaprop shows "Reservado"
- [ ] Argenprop shows "Reservado"
- [ ] Mercado Libre shows "Reservado"

**Step 3:** Update the Property & Contract Database — change the Status column to "Reserved."

**Step 4:** Note the change in your daily wrap-up.

### Status: "Sold" (Vendido) or "Rented" (Alquilado)

**Trigger:** The broker sends a WhatsApp message confirming the property is sold or rented.

**Step 1:** Log into Tokko Broker and **deactivate the listing immediately.**
- This is urgent — every minute the listing stays "Active" when it's actually gone creates two problems:
  1. You waste time answering inquiries for a property you can't sell
  2. Leads who fall in love with the listing will be told "it was sold days ago" — this damages the brokerage's reputation

**Step 2:** Verify the listing is deactivated on all three portals:
- [ ] Zonaprop — listing no longer appears in active searches
- [ ] Argenprop — listing no longer appears in active searches
- [ ] Mercado Libre — listing no longer appears in active searches

**Step 3:** Update the Property & Contract Database — change the Status column to "Sold" or "Rented."

**Step 4:** Note the change in your daily wrap-up.

---

## Daily Listing Check (Part of Morning Routine)

During the Morning Sprint or early in the day, do a quick scan of active listings:
- Are all prices current and correct?
- Are any properties showing "Active" when they should be "Reserved" or deactivated?
- Do any listings need a "Pending" indicator added?
- Are there any obvious display issues on the portals?

If you find a problem:
- **Red Zone** (wrong price, wrong currency, wrong availability): Fix immediately and WhatsApp the broker
- **Yellow Zone** (typo, photo issue, missing tag): Fix it and note in your daily wrap-up

---

## Common Mistakes to Avoid
- Changing a property status without the broker's explicit instruction — never assume
- Leaving a "Sold" or "Rented" property active on portals — deactivate immediately
- Taking down a "Reserved" listing — reserved properties stay visible
- Updating the price in Tokko but forgetting to verify it pushed correctly to all three portals
- Not updating the Property & Contract Database after a portal change
- Mixing up USD and ARS during a price update — always verify the currency toggle
