---
title: "Parts Deep Dive, Part 1: Picking the Right Part"
minutes: 45
video:
video_suggestion: >
  Shot at a parts bench in the shop. A lead technician holds up failed parts one at a time: a 150 W
  LED corn lamp with an E39 mogul base, a 4-foot T8 fluorescent lamp and a Type B LED tube, a 2-lamp
  T8 ballast, an LED troffer driver, a twist-lock photocell and a 12 V sign power supply. For each,
  the camera moves in close on the label while the lead reads out the specs that must match
  (base, wattage, voltage, color temperature, lamp count, start type, output current, dimming, load
  rating), then picks the matching part from truck stock and shows one "almost right" part and
  why it is wrong. End with the lead calling a supervisor about a driver whose label is unreadable.
---

## Our Standard

Parts are where most work orders go wrong, and they drive job costing and the customer's bill.
Our standard is simple:

> **Our rule:** **Every part used is on the work order, it is the right item, and it has the right
> quantity and unit.**

This lesson covers choosing the right part. The next lesson covers logging it in the app. At this
level you will often be logging parts that you install under supervision or that your lead
installs; the work order is still yours to get right.

## Step 1: Read the Label and Photograph It

Before you search the item list, **read the label on the old part and take a photo of it.** Then
match the new part on **every** spec in the tables below. **One wrong spec is the wrong part.**

If the old part's label is missing or unreadable, look for clues in the fixture label, past jobs and
the attachments on the work order (cut sheets, fixture schedules). Still not sure? Call your
supervisor.

> **Our rule:** Labels tell you what a part is rated for, not what voltage is actually at the
> fixture. Never rely on the label, the panel schedule or someone's word alone for voltage:
> **always measure with a meter.**

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you
> qualified for this task, wearing the required PPE and using a CAT-rated meter verified
> live-dead-live.

## Lamps and Bulbs

Match: lamp type (LED, HID, fluorescent), **wattage**, **base**, voltage, **color temperature** to
match the rest of the area, and length for tubes.

| Base | Where you see it |
|---|---|
| E26 medium screw | Standard "household" size: downlights, some wall packs |
| E39 mogul screw | Large screw base: HID and LED corn lamps in pole heads, high bays |
| G13 medium bi-pin | T8 and T12 fluorescent and LED tubes (pins 1/2 inch apart) |
| G5 miniature bi-pin | T5 and T5HO tubes |
| Single pin (Fa8) | 8-foot "slimline" instant-start tubes |
| Recessed double contact (R17d) | 8-foot HO tubes, common in older signs |
| 4-pin plug-in (such as G24q) | Compact fluorescent lamps in downlights |

**Color temperature (CCT)** is the color of the light in kelvin: 3000K is warm, 4000K is neutral,
5000K is cool white. A single 5000K lamp in a room of 3500K lamps looks wrong to the customer. Match
the area unless the work order says otherwise.

## LED Tubes: Type A, B and C

LED tubes that replace fluorescent tubes come in three main types. Picking the wrong type is a
safety problem, not just a paperwork problem.

| Type | How it works | What it means for the job and the work order |
|---|---|---|
| **Type A** ("plug and play") | Runs on the existing fluorescent ballast | Must be listed as compatible with that ballast. When the ballast fails, the tube goes out too. |
| **Type B** ("ballast bypass") | Ballast is removed; line voltage is wired to the sockets | The fixture is rewired and labeled as modified. Log the tubes and any sockets and connectors. Single-ended and double-ended tubes are wired differently, so follow the tube's instructions. |
| **Type C** (remote driver) | A separate LED driver powers the tubes | Log the driver too. |

> **Our rule:** For aging fluorescent, our company replaces with **Type B LED tubes** for the most
> part. HO fluorescent lamps in signs are **always** replaced with Type B LED tubes or an LED
> retrofit bar.

> **Safety:** Never put a Type B tube in a fixture that still has a ballast connected, or a
> fluorescent tube into a fixture that has been converted to Type B. That is why converted
> fixtures are labeled. Read the fixture label before you relamp.

## Fluorescent Ballasts

Match: **lamp type and count** (for example, 2-lamp T8), **input voltage** (120-277 V or 347-480 V),
**start type** (instant start or programmed start), and the wattage range on the label.

- **Instant start** ballasts start lamps quickly and are common in spaces where lights stay on.
- **Programmed start** ballasts are easier on lamps that switch on and off often, such as rooms
  with occupancy sensors. Do not swap one for the other without asking.
- Check the label's wiring diagram matches the fixture's lamp count.

At this level you replace ballasts only under supervision (see the Lockout/Tagout & Safe Relamping
course). Every removed magnetic ballast goes to the recycler, kept separate from suspect PCB ballasts
and counted. Record the count on the work order.

## LED Drivers

Match: **output** (current in mA for constant-current drivers, or voltage such as 12 V or 24 V for
constant-voltage drivers), **wattage**, **input voltage**, **dimming** (0-10V or none), and
**compatibility** with the fixture or LED board. Also check the size and mounting so it fits the
fixture.

Before you log a driver, check our **repair-or-replace** rules below: in many cases the right
"part" is a whole fixture, not a driver.

## HID Lamps and Ballasts

High-intensity discharge (metal halide, high-pressure sodium) lamps run on a ballast. Match wattage,
lamp type, base (usually E39 mogul) and the ballast's lamp type and wattage.

> **Our rule:** When an HID ballast has failed on a fixture **up to 400 W**, install an **LED
> ballast-bypass "corn cob" lamp** stocked on your vehicle. Larger than 400 W: gather information on
> the fixture and ballast, including the line voltage (measured with a meter by a qualified person),
> and the office decides.

Log the corn lamp as the exact item (wattage, base, CCT, voltage range), and record the removed
ballast for recycling.

## Photocells, Timeclocks and Contactors

| Part | Match |
|---|---|
| Photocell | Voltage (single voltage or a wide range such as 105-305 V), style (**twist-lock** or **button/hardwired**), load rating, and the number of pins on twist-lock (3-pin, or 5/7-pin when dimming is used) |
| Timeclock | Voltage, number of circuits or channels, mechanical or digital, astronomic or not |
| Contactor | **Coil voltage**, **number of poles**, and amp rating |

> **Scope varies by state and city.** Some places reserve control wiring, contactor replacement or
> fixture rewiring for licensed electricians. The technician follows the stricter of company policy
> and local rules; if you are not sure, ask your supervisor.

## Wire, Conduit and Fittings

Match the **gauge or size**, the wire type (fixture wire, THHN) and, most important for the work
order, the **unit of measure**: feet, each, or sticks. **Measure what you actually used.** Twelve
feet of wire logged as "1" bills the customer for one foot, or one roll, and both are wrong.

## Fixtures and Heads

For retrofits and replacements, match the model or cut sheet in the work order attachments,
**wattage**, **CCT**, **mounting** (slip fitter, arm, yoke, trunnion), **voltage**, and for poles, the
light distribution the job calls for.

## Repair or Replace: Our Decision Guide

Often the right part to log is decided before you get to the item list. Our company's rules:

| What failed | What you do |
|---|---|
| LED driver, interior troffer (2x4, 2x2) or can/downlight | **Replace the fixture** with the one on your vehicle, not the driver, unless it is a specialized setting (high-end retail, decorative). |
| LED driver, exterior wall pack or pole fixture up to 150 W | Check for a **matching stocked driver** first; otherwise replace the fixture from your vehicle. |
| HID ballast up to 400 W | LED ballast-bypass corn lamp from your vehicle. |
| Aging fluorescent | Type B LED tubes for the most part. If the site already has a mix of LED and fluorescent, in most cases replace old with new. |
| HO fluorescent lamps in signs | Always Type B LED tubes or an LED retrofit bar. |
| Larger HID, decorative or specialized fixtures, discontinued, costly or delicate fixtures, or anything you have no replacement for on the vehicle | **Gather information and photos** of both the failed part and the fixture (labels, model, line voltage measured by a qualified person); the office decides. |

**Discontinued is not always obvious.** Even newer-looking fixtures can be discontinued. Unless you
personally know the replacement, do not assume: let the office and sales decide.

If the work order history has no clear note on which product to use, ask the site manager and put a
note in the app for future service (the visit summary and notes lesson shows how).

## If You Are Not Sure, Do Not Guess

Check View Past Jobs and the attachments, then call your supervisor. Installing the wrong voltage or
the wrong ballast type is a **safety and callback problem**, not just a paperwork problem.

> **Think ahead:** Before you leave the shop on a visit for "parking lot lights out," list the
> parts you would need for the three most likely causes (failed lamp, failed photocell, failed
> ballast or driver), check the past jobs for the specs, and confirm each one is on the truck. If a
> critical fixture could be left dark, plan now what you would offer the site manager.

## Key Takeaways

- Our standard: every part used is logged, it is the right item, with the right quantity and unit.
- Read and photograph the old label first; match every spec. One wrong spec is the wrong part.
- Lamps: type, wattage, base, voltage, CCT, length. Tubes: know Type A, B and C.
- Ballasts: lamp type and count, voltage, start type. Drivers: output, wattage, voltage, dimming, fit.
- Follow our repair-or-replace guide; when in doubt, gather info and photos and let the office decide.
- Always measure voltage with a meter (qualified persons only); never rely on labels alone.
