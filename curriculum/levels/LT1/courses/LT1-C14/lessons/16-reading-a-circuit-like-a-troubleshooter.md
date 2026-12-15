---
title: "Reading a Circuit Like a Troubleshooter"
minutes: 60
video:
video_suggestion: >
  On a de-energized training board with a breaker, switch, junction box, thermal protector and two
  fixtures, a trainer traces the hot, switch leg, neutral and ground with colored tape. Then,
  energized behind a guard and in proper PPE, a qualified person shows the readings across an open
  switch, a closed switch, a good lamp socket and an opened thermal protector, and a clamp reading
  on the switch leg, while the trainee records each number and explains what it means.
---

## Every Procedure Is a Walk Along the Circuit

Our company's troubleshooting procedures use the same phrases over and over: "check power," "test line
voltage across the hot and neutral," "test the switch leg," "check continuity," "verify line and load."
Each one is a question about **where along the circuit path** current stops flowing. This lesson
connects the fundamentals from this course to those field phrases. The Tools & Basic Meter Use course
teaches how to operate the meter; this lesson teaches what the readings **mean**.

## The Path in a Typical Lighting Circuit

Follow current from the source and back (Lesson 13):

1. **Panel and breaker:** the source and the protection.
2. **Hot (ungrounded) conductor:** usually black, red or another color. White or gray is used as a hot only when it is re-marked (for example, a white wire in a switch loop wrapped with black tape); green is never a current-carrying conductor.
   Carries current to the control.
3. **Switch or control:** in series with the load. The wire leaving the switch toward the fixture is
   the **switch leg** (switched hot).
4. **Junction boxes:** splices where the circuit branches to more fixtures.
5. **Fixture:** whip, ballast or driver, sockets, lamp. Some fixtures include a **thermal protector**, a
   heat-sensing switch in series that opens if the fixture overheats.
6. **Neutral (grounded conductor):** usually white or gray. Returns current to the panel.
7. **Equipment ground:** green, green-yellow or bare. Carries current only during a fault.

## Line and Load

Every control device has two sides:

| Term | Meaning | Example |
|---|---|---|
| **Line** side | Where power comes **in** from the source | Hot from the breaker at a switch, time clock or photocell |
| **Load** side | Where power goes **out** to the equipment it controls | Switch leg to the fixtures |

A device wired backward (line and load swapped) may not work, may stay energized when "off," or may be
damaged. Several company procedures (time clocks, photocells, contactors) start by confirming line and
load are on the correct terminals.

## What a Voltage Reading Tells You

A voltmeter shows the **difference** in voltage between its two probes. That leads to rules that sound
backward at first but solve many calls.

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

| Where you measure | Reading | What it means |
|---|---|---|
| Hot to neutral at the fixture | Full circuit voltage (for example, 120 or 277 V) | Power is reaching the fixture |
| Hot to neutral at the fixture | 0 V | An open somewhere upstream: breaker, switch, splice, or the neutral |
| Hot to ground present, hot to neutral 0 V | (two readings) | The **neutral** is open (dangerous; report it) |
| Neutral to ground, lights on | A few volts | Normal: small drop on the neutral under load |
| Neutral to ground | Large voltage (tens of volts or more) | Open or overloaded neutral, or a shared-neutral problem: stop and report |
| Across a **closed** switch or good fuse | About 0 V | Same voltage on both sides: no break |
| Across an **open** switch, blown fuse or opened thermal protector | Full circuit voltage | The break is right there |
| Switch leg to neutral with switch on | Full voltage | The switch is passing power |
| Switch leg to neutral with switch on | 0 V | Switch failed, or no power reaching it |
| At the panel vs. at the last fixture, lights on | Several volts lower at the fixture | Voltage drop on the run (Lesson 14), or a bad splice |

The key idea: **voltage appears across an open.** With no current flowing, there is no voltage drop
anywhere else in the loop, so the whole source voltage shows up across the break.

## What a Clamp (Current) Reading Tells You

A clamp meter around **one** conductor shows the current flowing in it (Lesson 2). Compare it with what
you expect from the labels (Lesson 6).

| Reading on the circuit | What it suggests |
|---|---|
| About what the fixtures' input watts ÷ volts predicts | Normal load |
| Zero, with voltage present at the fixtures | Fixtures not drawing: failed drivers or ballasts, or an open after the clamp point |
| Much higher than expected | Overload, extra equipment on the circuit, or a developing fault |
| Hot and neutral currents not equal (simple 2-wire circuit) | Current leaking to ground, or a shared neutral carrying other circuits' current |

## What a Continuity Reading Tells You

Continuity (or resistance) testing sends a small current from the meter's own battery through a part. It
is done **only with power off and verified dead**.

| Part tested | Good result | Bad result |
|---|---|---|
| Incandescent or halogen lamp | Low resistance (a few ohms to a few tens of ohms, cold) | OL / open: filament broken |
| Fuse | Near 0 Ω | OL: blown |
| Switch, on position | Near 0 Ω | OL: failed open |
| Switch, off position | OL | Near 0 Ω: failed closed (welded) |
| Thermal protector (cool) | Near 0 Ω | OL: opened, or failed |
| Length of wire | Near 0 Ω end to end | OL: broken wire or loose splice |
| Hot to ground on a disconnected fixture | OL | Low reading: a ground fault in the fixture |

Remove the part from the circuit, or disconnect one end, so other paths do not fool the meter.

> **Safety:** Energized voltage and current measurements are taken only by persons trained and
> authorized under the employer's NFPA 70E program, with the right PPE and a CAT-rated meter checked on a
> known source first. At this level, you assist and record. Before touching any conductor, lock out and
> verify absence of voltage live-dead-live.

## Open, Short and Ground Fault: Field Symptoms

| Fault | What happens | What you see |
|---|---|---|
| **Open** | Path broken; no current | Fixture or group dark; breaker stays on |
| **Short circuit** | Hot touches neutral; very high current | Breaker trips immediately when switched on; scorch marks |
| **Ground fault** | Hot touches ground or metal; high current | Breaker or GFCI trips; possible shock hazard on metal parts |
| **High-resistance connection** | Loose or corroded splice adds resistance | Heat, discoloration, flicker, dim lamps, intermittent operation |

A breaker that trips again after one reset means a short, ground fault or overload is still there. Do
not reset it again; report it.

## Putting It Together: An Incandescent Example

Our incandescent troubleshooting sequence (check the lamp, check power, check the switch, check the
socket, check the thermal protector) is a walk along the path:

1. **Lamp:** continuity test with the lamp removed, or swap with a known-good lamp.
2. **Power:** hot to neutral at the fixture (qualified person).
3. **Switch:** switch-leg voltage with the switch on (qualified person), or continuity with power off.
4. **Socket:** with power off, check that the center contact springs up to touch the lamp and is not
   burnt.
5. **Thermal protector:** with power off and the fixture cool, check continuity. An open protector
   usually means the fixture overheated: a lamp too large, or insulation packed around a fixture not
   rated for contact with insulation. Fix the cause, not just the part.

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

## Putting It Together: An LED Troffer Example

A single LED troffer is dark; the rest of the row works.

1. The rest of the row works, so the breaker, switch and shared wiring are fine. The problem is in this
   fixture's branch (Lesson 8).
2. With the fixture opened safely, a qualified person checks input voltage at the driver: present?
3. If input voltage is present and the LEDs are dark, the driver output or the LED board has failed.
   (Output checks on a live driver are also readings for qualified persons only.)
4. If no input voltage, the problem is the whip or splice feeding this fixture: lock out and check
   continuity and connections.
5. Apply our repair-or-replace guide: for most standard interior troffers with a failed driver, replace
   the fixture with the one on your vehicle.

## When to Stop

- **Stop work** for any safety reason: an unexpected voltage, a shared neutral, a burned panel, water in
  equipment, a reading you do not understand. No permission is needed to stop for safety. Make the area
  safe and call your supervisor.
- **Critical fixtures:** if you cannot restore a critical fixture today, never leave the site with it
  out unless you have discussed a plan with the site manager, including taking parts or a fixture from
  a less critical location.

> **Safety check:** A fixture is dark, and a qualified co-worker reads 277 V from hot to ground but 0 V
> from hot to neutral. Name the fault, the hazards it creates for you and for others in the building,
> and the controls you need before anyone touches that fixture's neutral. Who do you report it to?

## Key Takeaways
- Every "check power" step asks where along the path current stops.
- Line is where power comes in; load is where it goes out. Confirm before blaming a device.
- Voltage appears across an open: full voltage across an open switch, blown fuse or tripped thermal protector.
- Hot-to-ground voltage with no hot-to-neutral voltage means an open neutral; report it.
- Clamp readings should match what the labels predict; unequal hot and neutral currents point to leakage or a shared neutral.
- Continuity tests are done only de-energized and with the part isolated; live readings are for qualified persons only.
