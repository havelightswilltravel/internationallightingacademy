---
title: "Building Voltage Systems: 120/240, 120/208 and 277/480 V"
minutes: 65
video:
video_suggestion: >
  Walk through a commercial electrical room with a qualified electrician (panels closed). Read the
  nameplates on a 120/208 V panel and a 277/480 V panel and explain what each voltage means. An
  animation shows one sine wave (single-phase) and then three overlapping sine waves (three-phase).
  Then show fixture and ballast labels marked 120 V, 277 V and 120-277 V universal, and a panel
  schedule that turns out to be wrong when a qualified person measures the circuit with a meter.
---

## Where Building Voltages Come From

The utility delivers power to a building through a **transformer**, either on a pole, on a pad outside,
or in a vault. How that transformer is wired determines which voltages are available in the building.
From the service, power goes to **panelboards**, and from each panel, **branch circuits** go out to the
fixtures.

At this level you need to **recognize** the common systems, know which voltages are present, and match
fixtures and parts to the circuit. The Electrical Fundamentals II course explains how the systems work
in more depth.

## Single-Phase and Three-Phase, in Simple Terms

- **Single-phase** power has **one** AC sine wave. Homes and small shops usually have single-phase
  service.
- **Three-phase** power has **three** AC sine waves on three separate hot conductors, each peaking at a
  different moment, one-third of a cycle apart. Picture three people pedaling a bicycle together, each
  pushing at a different point in the turn: the power is smoother and steadier than one person pushing.
  Commercial and industrial buildings use three-phase because it delivers more power efficiently and
  runs large motors well.

The three hot conductors in a three-phase system are called **phases**, usually labeled **A, B and C**
(sometimes L1, L2, L3).

A lighting fixture is a single-phase load. In a three-phase building, each 120 V or 277 V fixture
connects between **one phase and the neutral**. Circuits are spread across phases A, B and C so the load
is shared evenly.

## Common Building Voltages

| System (nameplate) | Common in | Voltages available | Typical lighting use |
|---|---|---|---|
| **120/240 V, single-phase, 3-wire** | Homes, small shops, small buildings | 120 V (hot to neutral), 240 V (hot to hot) | 120 V fixtures |
| **120/208 V, three-phase, 4-wire wye** (also written 208Y/120 V) | Offices, schools, retail, apartments | 120 V (phase to neutral), 208 V (phase to phase) | 120 V fixtures; some 208 V fixtures |
| **277/480 V, three-phase, 4-wire wye** (also written 480Y/277 V) | Larger commercial and industrial buildings, warehouses, big-box stores, parking lots | 277 V (phase to neutral), 480 V (phase to phase) | **277 V** fixtures (very common); 480 V for some HID and site lighting |

"Wye" describes how the transformer's three coils are connected: like the letter Y, with the neutral at
the center point.

### How the Numbers Relate
- 240 V = 2 × 120 V (single-phase: two hots, each 120 V from the neutral, on opposite halves of the
  transformer winding).
- 208 V ≈ 120 V × 1.732 (three-phase).
- 480 V ≈ 277 V × 1.732 (three-phase).

The number 1.732 is the square root of 3. It comes from the three-phase waves being one-third of a cycle
apart: two phases are never at their peaks at the same moment, so the voltage between them is 1.732
times (not 2 times) the phase-to-neutral voltage.

### What This Means for a Fixture Connection

| Connected between | On 120/208 V | On 277/480 V |
|---|---|---|
| One phase and the neutral | 120 V | 277 V |
| Two phases (hot to hot), no neutral | 208 V | 480 V |

A fixture connected **hot to hot** has two hot conductors and no neutral. Both wires are hot. A
two-pole breaker feeds it, and both conductors must be locked out before you work on it.

## Other Systems You May Run Into

- **120/240 V three-phase "high-leg" delta.** Found in some older buildings and small commercial
  services. One phase, the **high leg**, measures about **208 V to the neutral** instead of 120 V. The
  NEC requires the high leg to be marked **orange**. A 120 V fixture connected to it is destroyed
  instantly. This is one more reason you never assume.
- **347/600 V** systems are common in **Canada**, with fixtures rated 347 V.
- **240 V and 480 V** delta systems without a neutral serve motors and some equipment.

> **Safety:** 277 V is not "just a little more" than 120 V. It is more than twice the voltage, with more
> than twice the shock current through the same body resistance. In commercial buildings, assume
> lighting circuits may be 277 V until a meter says otherwise, and remember that a 277/480 V panel also
> contains 480 V between phases.

## Nominal vs. Actual Voltage

Values like 120, 208 and 277 are **nominal** (named) values. Actual measured voltage varies a few
percent with load and utility supply. A reading of 116 V or 124 V on a 120 V circuit is normal; ANSI
C84.1 sets the normal service voltage range at about ±5%. Older references and some co-workers may say
110, 115, 220, 230, 440 or 460 V for the same systems.

| Nominal | Normal range (about ±5%) |
|---|---|
| 120 V | about 114 to 126 V |
| 208 V | about 198 to 218 V |
| 277 V | about 263 to 291 V |
| 480 V | about 456 to 504 V |

A reading far outside these ranges is a problem to report.

## Matching Equipment to Voltage

Every ballast, driver and fixture label lists its input voltage:

| Label marking | Meaning |
|---|---|
| 120 V | 120 V only |
| 277 V | 277 V only |
| 120-277 V (universal, "UNV") | Works on any voltage from 120 to 277 V (covers 120, 208, 240 and 277 V circuits) |
| 347 V or 347-480 V | Used on higher-voltage systems (347 V is common in Canada) |

Connecting a 120 V-only ballast or driver to 277 V will destroy it, often immediately and sometimes with
smoke or a pop. Connecting a 277 V-only ballast to 120 V usually means the lamps will not start.

## Always Measure: Never Trust Labels or Panel Schedules

> **Our rule:** Always measure the circuit voltage with a meter. Never rely on the panel schedule, a
> label, a wire color or anyone's word, including a supervisor's, to know the voltage.

Why this rule exists:

- **Panel schedules** are often handwritten years ago and never updated after remodels.
- **Panel labels** may describe the original building, not the current one.
- **Fixture labels** tell you what the fixture was built for, not what it is connected to. A previous
  installer may have put the wrong fixture on the wrong circuit.
- **Wire colors** are conventions, not guarantees, and the high leg may not be marked.
- A building can have **both** 277/480 V and 120/208 V panels, fed through a step-down transformer.

If you have not yet been deemed qualified to measure live voltage, a qualified person takes the reading
while you watch and record it. Record the measured voltage on the work order, so the office orders the
right parts.

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

> **Company stance; your company decides its own.** At our company, a technician working under the
> supervision of an electrician may remove a panel's dead front and replace a breaker. Other companies
> may set a stricter rule, and local licensing may require more; follow your company's written policy.
> Opening a panel is energized-work exposure: the qualified-person rule, PPE and approach boundaries
> still apply. Never on your own, and never main breakers, switchgear, switchboards or medium voltage.

> **Think ahead:** The work order says, "Replace ballast, 120 V, back office." You arrive and find the
> building is a large distribution center with 277/480 V panels. What does this tell you about the work
> order? What will you do before choosing a ballast, and what will you bring so a wrong voltage does not
> cost a return trip? (Carry universal-voltage parts when you can, have the voltage measured, and
> correct the work order.)

## Key Takeaways
- Single-phase has one sine wave; three-phase has three, one-third of a cycle apart, on phases A, B and C.
- Common systems: 120/240 V single-phase, 120/208 V three-phase wye and 277/480 V three-phase wye.
- Phase to neutral gives 120 or 277 V; phase to phase gives 208 or 480 V (× 1.732); hot-to-hot fixtures have two hot wires.
- Watch for the orange high leg (about 208 V to neutral) on high-leg delta systems.
- Universal (UNV) drivers and ballasts accept 120-277 V; 120 V-only parts are destroyed on 277 V.
- Always measure voltage with a meter; panel schedules, labels, wire colors and people's word can all be wrong.
