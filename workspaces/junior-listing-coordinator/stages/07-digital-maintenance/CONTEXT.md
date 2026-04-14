# Stage 07 — Digital Maintenance

## Purpose
Perform the daily 3:30 PM "sweep" of all active listings across every platform to ensure data accuracy and visual consistency. Real estate sites can be glitchy — your job is to catch and fix errors before a buyer sees them.

---

## When
Every day at **3:30 PM** — this is a standing task, not optional.

---

## The Sweep Checklist

For EVERY active listing, check the following on each platform:

### 1. Zillow
- [ ] Listing is showing as "Active" (not stuck on "Coming Soon" or disappeared)
- [ ] Hero/cover photo is the correct one (syndication sometimes substitutes a random photo)
- [ ] Price is correct and current
- [ ] All photos are present and in the right order
- [ ] Description is complete (not truncated by syndication)
- [ ] No formatting errors in the description
- [ ] Agent contact information is correct

**If the Hero photo is wrong:**
1. Log in to Zillow Premier Agent
2. "Claim" the listing if not already claimed
3. Manually override the cover photo to the correct Hero shot

### 2. Redfin
- [ ] Listing is active and displaying correctly
- [ ] Price matches MLS
- [ ] Photos are present and properly oriented
- [ ] Description synced correctly

### 3. Company Website (Lofty/Sierra Interactive)
- [ ] Listing appeared via the IDX feed
- [ ] Premium content is displaying (Matterport 3D tour, YouTube video)
- [ ] Embeds are working (not broken iframes or dead links)
- [ ] Photos loaded correctly on both desktop and mobile
- [ ] Price and specs match MLS

### 4. MLS (Source of Truth)
- [ ] If any discrepancy is found on a third-party site, check the MLS first
- [ ] If MLS is correct, the issue is a syndication delay — re-check in 30 minutes
- [ ] If MLS has the error, fix it at the source immediately — everything downstream will update

---

## Common Issues and Fixes

| Problem | Cause | Fix |
|---------|-------|-----|
| Wrong cover photo on Zillow | Syndication glitch | Claim listing on Zillow Premier Agent, manually set correct photo |
| Price mismatch between platforms | Syndication delay after a price change | Verify MLS is correct, wait 60 minutes, re-check |
| Photos sideways or tiny | Vertical photo uploaded without cropping | Re-crop to horizontal, re-upload to MLS |
| Description cut off | Character limit on third-party site | Edit the MLS description to front-load key info within the character limit |
| Listing not appearing on company site | IDX feed delay | Wait 2–4 hours; if still missing, check IDX settings in the CRM backend |
| 3D tour embed not loading | Broken Matterport link | Re-grab the embed code from Matterport and re-paste into the website |
| "Coming Soon" status not updated | MLS status change not propagated | Verify MLS status is set to "Active," then allow syndication time |

---

## Post-Price-Drop Protocol

When the Broker or an agent announces a price drop:
1. **Update MLS first** (source of truth)
2. Update the Listing Health Tracker (Stage 06)
3. During your 3:30 sweep, verify the new price has synced to Zillow, Redfin, and the company site
4. If it hasn't synced after 60 minutes, manually intervene on the platforms where you have access

---

## Post-Status-Change Protocol

When a listing moves from "Active" to "Under Contract" or "Sold":
1. **Update MLS first**
2. Update the Listing Health Tracker
3. Verify status change propagated to all platforms
4. If "Sold": Schedule sign removal through SignPost Pros (see Stage 05)
5. Move the listing to the appropriate tab in the Tracker

---

## If You Find a Problem You Can't Fix

- Screenshot the issue
- Note the platform, listing address, and what's wrong
- Include it as a **Blocker** in your 4:15 PM "3x3" Slack report
- If it's a factual error visible to buyers (wrong price, wrong address), treat it as urgent — Slack the Broker immediately, don't wait for the daily sync

---

## Output
- All active listings verified as accurate and visually consistent across every platform
- Any sync errors caught and fixed the same day
- Issues you can't resolve flagged in the daily Blocker report
- Buyers see a professional, accurate digital storefront no matter where they look
