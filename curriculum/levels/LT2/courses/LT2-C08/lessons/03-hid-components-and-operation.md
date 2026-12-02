---
title: HID Lamps, Ballasts, Ignitors and Capacitors
minutes: 35
video:
video_suggestion: >
  On a bench, a tech opens a de-energized 400 W pulse-start metal halide high-bay ballast
  kit and identifies the core-and-coil ballast, capacitor and ignitor, reads each label, and
  shows the multi-tap leads. Then energizes a test fixture behind a shield to show warm-up,
  turns it off and back on to demonstrate the restrike delay, timing it on screen.
---

## The HID Family

High-intensity discharge (HID) lamps make light from an arc inside a small, high-pressure arc
tube. You met the types in the Light Sources & Fixture Basics course; here is what matters for service.

| Lamp | Light color | Typical use | Notes |
|---|---|---|---|
| Metal halide (MH) — probe start | White | Older high-bays, sports, parking | Uses a starting electrode (probe); no ignitor |
| Metal halide — pulse start | White | Newer high-bays, area lights | Uses an ignitor; better lumen maintenance and faster restrike than probe start |
| Ceramic metal halide (CMH) | White, good color rendering | Retail, display | Typically pulse start or electronic ballast |
| High-pressure sodium (HPS) | Golden/orange | Roadways, parking, warehouses | Uses an ignitor; long life |
| Mercury vapor (MV) | Bluish-white | Very old installations | Manufacture/import of MV ballasts was banned under the Energy Policy Act of 2005 (effective 2008) |

All HID lamps contain mercury and are managed as universal waste (the Lamp Recycling, Universal Waste and PCB Ballasts course).

## Warm-Up and Restrike

HID lamps take minutes to reach full output and **cannot restart immediately when hot**. The
arc tube pressure must drop before the ballast's starting voltage can strike the arc again.

| Lamp | Warm-up to near full output | Hot restrike (typical) |
|---|---|---|
| Probe-start MH | about 2–5 min | about 10–20 min |
| Pulse-start MH | about 2–4 min | about 2–8 min |
| HPS | about 3–5 min | about 1 min |

Times vary by lamp and fixture — check lamp data. Customers often think a fixture is broken
after a momentary power blip; explaining restrike saves unnecessary service calls. It is also
why HID is a poor match for occupancy sensors and why life-safety lighting cannot rely on HID
alone.

## The Ballast

Like a fluorescent ballast, an HID ballast provides starting voltage and limits lamp current.
Most field units are **magnetic core-and-coil** ballasts, often sold as a kit with a capacitor
and (for pulse-start MH and HPS) an ignitor. Electronic HID ballasts also exist.

| Magnetic circuit type | Characteristics |
|---|---|
| Reactor (R) | Simplest; requires line voltage close to lamp needs; poor regulation |
| High-reactance autotransformer (HX) | Steps voltage up; moderate regulation |
| Constant-wattage autotransformer (CWA) | Most common for MH and many HPS; holds lamp watts fairly steady over about ±10% line voltage |
| Constant-wattage isolated (CWI) | Separate windings; isolates lamp from line |
| Magnetic regulator (Mag Reg) | Best regulation; heavy; used in some HPS applications |

**Match the ballast to the lamp's ANSI code** (for example "M" codes for metal halide and
"S" codes for HPS, printed on the lamp and ballast). Wattage alone is not enough. A 400 W
probe-start lamp and a 400 W pulse-start lamp use different ballasts and are **not
interchangeable**.

### Multi-tap ballasts

Many HID ballasts are **quad-tap** (120/208/240/277 V) or **five-tap** (adding 480 V). There
is a common lead and one lead per voltage.
- Connect the common lead and **only** the tap that matches the measured supply voltage.
- Insulate each unused tap **individually** with its own connector or as the ballast
  instructions specify. Never twist unused taps together — they are at different voltages.
- Connecting a 277 V supply to the 120 V tap will burn out the ballast and lamp; connecting
  120 V to the 277 V tap gives no start or very poor operation.

## The Capacitor

Most CWA-type HID ballasts use a capacitor in the lamp circuit to help regulate lamp current
and improve power factor.

- Rated in **microfarads (µF)** and **AC voltage** (for example "24 µF 400 VAC"). A replacement must
  **match the µF rating** specified for the ballast; its **voltage rating may be equal or
  higher**, never lower.
- Often has a stated tolerance (commonly ±6%).
- Failure signs: bulging or split case, leaking, burnt terminals; lamp won't start, runs dim,
  or ballast runs hot.
- **Stores charge.** Many have internal bleed resistors, but they can fail.

> **Safety:** After lockout and verification, **discharge the capacitor** before handling it:
> short its terminals with an insulated-handle screwdriver or, better, through a discharge
> resistor tool, then verify 0 V across the terminals with your meter. Never assume a bleed
> resistor did its job.

## The Ignitor

Pulse-start MH and HPS lamps have no starting probe, so an **ignitor** produces short
high-voltage pulses — typically in the range of a few kilovolts (often roughly 2.5–4 kV for
HPS) — to break down the gas and start the arc. Once the lamp lights, the ignitor stops
pulsing.

- Ignitors are usually small cylindrical or rectangular modules with three leads (often
  marked for lamp, common and tap connections — follow the diagram).
- They have limits on the **distance** between the ignitor and the lamp (lead length and
  capacitance affect pulse strength). Remote-ballast installations must follow the
  manufacturer's distance limits.
- Some ignitors are "non-cycling" — they stop trying after a period if the lamp won't start,
  which reduces stress on the ballast when a lamp has failed.

> **Safety:** Ignitor pulses can destroy a multimeter and injure you. Never measure at an HID
> socket with the ignitor connected and the circuit energized. Use the manufacturer's test
> procedure (which typically requires disconnecting the ignitor) or test by substitution.

## The Outer Bulb: Breakage, UV and Self-Extinguishing Lamps

Most HID lamps have two glass parts: the small **arc tube** that makes the light, and the
larger **outer bulb** around it. The outer bulb does more than protect the arc tube. On mercury
vapor and metal halide lamps it also **blocks most of the ultraviolet (UV)** the arc produces.
If the outer bulb cracks or breaks, some lamps **keep running**. Because the arc tube is still
lit, the fixture looks normal, but it is now giving off strong short-wave UV. People under it
can get painful eye injuries (like "welder's flash") and skin burns, sometimes hours after
exposure. This has happened in gyms and warehouses where a ball or forklift mast cracked a lamp.

Lamp markings tell you how a lamp behaves when the outer bulb breaks:

| Marking (on lamp or carton) | Meaning | Where it can go |
|---|---|---|
| **T** (self-extinguishing) | Built to shut itself off within a short time (typically about 15 minutes) after the outer bulb breaks | Preferred where people are below, especially in open fixtures |
| **R** (non-self-extinguishing) | Keeps running with a broken outer bulb; the carton carries a UV warning | Only in fixtures with a lens or other shielding, per the label |
| **O** (open-rated, "protected") | Has an extra shroud around the arc tube that has passed a containment test | May be used in open fixtures (see Lesson 4 for "E" vs "O") |

HPS lamps do not produce dangerous UV the same way, but a broken HPS outer bulb still means
the lamp must come out. Air reaching the hot parts ruins the lamp, and broken glass can fall.

**Field rules:**
1. If you see a cracked, broken or missing outer bulb on a **lit** lamp, keep people out from
   under it and turn the fixture off. Don't look at the lamp while you do it.
2. Lock out and verify absence of voltage. Let the lamp cool for at least 10 minutes, then
   remove it with cut-resistant gloves and safety glasses. Put it in a container for broken
   lamps (the Lockout/Tagout & Safe Relamping course).
3. Replace it with the **same ANSI code**, and the same open/enclosed and T/R rating the
   fixture label requires. Do not put an "R" or "E" lamp in an open fixture.
4. Replace any cracked or missing lens or guard. In gyms and other areas where things get hit,
   recommend wire guards or a retrofit to LED.
5. Note on the work order what broke the lamp, if you can tell, and tell the site contact if
   anyone was under the fixture.

## Key Takeaways
- HID types: probe-start MH, pulse-start MH, CMH, HPS, and legacy MV; all contain mercury.
- A broken outer bulb on an MV or MH lamp can leak harmful UV while the lamp still runs. Turn it
  off, keep people out, and replace it with the correct T/R and open/enclosed rated lamp.
- HID lamps need minutes to warm up and cannot restrike immediately when hot.
- Match the ballast to the lamp's ANSI code, not just wattage; probe- and pulse-start parts are not interchangeable.
- On multi-tap ballasts, connect only the tap matching measured voltage and insulate each unused tap individually.
- Capacitors store charge — discharge and verify 0 V before handling.
- Ignitors produce kilovolt pulses; never meter an energized HID socket with the ignitor connected.
