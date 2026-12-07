---
title: "Setting Up Work Orders Before Dispatch"
minutes: 45
video:
video_suggestion: >
  At the office computer, an OM and a dispatcher set up a new property in BuildOps: they add the pole lights as
  individual assets (P1 to P8), write property instructions with the gate code and lift parking spot, attach the
  fixture schedule, and write a visit description that says exactly what this visit is for. Then they open the
  required-sections settings and talk through why each section is required.
---

## The Office Controls What the Tech Sees

In BuildOps, the office decides which Report sections appear on a visit and which are **required**. A required
section left open shows a red triangle, and the tech cannot finish until it is completed (or bypassed, if the office
allows a bypass). This is one of the most powerful tools the OM has: it turns "please remember" into "you cannot
finish without it."

## Company Decisions Behind the Setup

Several settings are company decisions. If your office does not have a written answer for each, ask leadership for our
company's rule and write it into the setup notes, so every dispatcher and every office applies the same one:

| Decision | Why it matters |
|---|---|
| Which Report sections are required (forms, photos, assets, purchase orders) | Determines what techs cannot skip |
| Field order detail: receipt photo only, or full line items | Drives job costing and audit trail |
| The exact name of the catch-all item in the item list | Techs must find it to log parts not in the list |
| Break vs. Pause (paid vs. unpaid) on the visit clock. Our company does not use BuildOps timesheets; hours go in a separate time app | Billing accuracy and fairness |
| Which jobs require a customer signature (most do; some do not), so the work order tells the tech | Customer record; techs explain a required signature they cannot get in the internal notes |
| How quickly the supervisor reviews and scores work orders (the supervisor scores practice work orders) | Coaching only works when it is fast |
| Which work order areas the trainer has new techs focus on for our current procedure | The procedure changes over time; techs train on all areas |

A common practice is to make **before photos, after photos, inventory items, purchase orders, assets and the visit
summary** required on service visits, because those are the sections that drive billing, proof of work and history.
The "No Inventory Item Used," "No Items Purchased," "No Forms Used" and "No Asset Worked On" buttons still let a tech
complete a required section honestly when nothing applies.

## Write a Visit the Tech Can Plan From

Techs are taught to read the whole visit before they roll. Give them something worth reading.

- **Visit Description vs. Job Issue.** The Job Issue is the overall problem. The Visit Description is what **this**
  tech is responsible for on **this** visit. A job can have several visits. Write the visit description as a clear
  task: "Replace failed driver in 2x4 troffer, Suite 120 break room. Driver ordered and in the shop, bin 14."
- **Property Instructions.** Gate codes, entrance, where the panel and lift parking are, site rules, hours. Update them
  whenever a tech reports something new in internal notes.
- **Contact and Authorized By.** Who to check in with. If blank, the tech has to call the office from the site.
- **NTE (not to exceed).** The dollar limit the customer approved. The tech must stop and flag before going over it.
- **Notes from the Office and attachments.** Cut sheets, fixture schedules, photos from the last visit, the
  repair-or-replace decision already made for this site.
- **Past jobs.** Make sure past visits were closed correctly, because View Past Jobs is the fastest way for the next tech
  to know which part to load.

## Assets and Pre-Loaded Parts

- **Set up assets individually** (pole P1 to P8, each sign, each troffer area) so techs can check the specific asset
  they worked on. Checking an asset-type header selects every asset in it, which corrupts the history.
- **Maintenance tasks** can carry pre-loaded parts (the briefcase icon). The tech uses Add Items to Visit Report, choosing
  the source, and the items flow into Inventory Items. Keep pre-loaded lists accurate, or techs will log parts they
  never used.

> **Safety check:** Before dispatching, ask what the tech will need to do this visit safely: a lift (and is it
> inspected and available?), a second person, lockout on an unfamiliar panel, traffic control if parking in the street,
> work over the public. If the visit needs it, say so in the notes and send it. A tech should never discover on site
> that the job needed equipment nobody sent.

## Key Takeaways
- The office controls which Report sections are required; required sections turn reminders into rules.
- Get written company answers for required sections, field order detail, the catch-all item, break vs. pause, no-signature policy and review timing.
- Write a visit description that says exactly what this visit is for, and keep property instructions current.
- Set assets up individually and keep pre-loaded parts accurate.
- Send the safety equipment and people the job needs; never let a tech discover it on site.
