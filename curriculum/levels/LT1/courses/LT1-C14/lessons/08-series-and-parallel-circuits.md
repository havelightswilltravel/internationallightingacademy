---
title: "Series & Parallel Circuits"
minutes: 70
video:
video_suggestion: >
  On a training board, wire three lamps in series and three in parallel. Remove one lamp from each
  and show the difference (all go out vs. the others stay lit), then measure, with the board
  de-energized, the total resistance of each arrangement. Then show a real ceiling with several
  troffers on one circuit and explain that they are in parallel, open an old two-lamp fluorescent
  fixture with a series-wired ballast and show why both lamps go out together, and close with an
  LED board showing its series strings.
---

## Two Basic Ways to Connect Loads

Every circuit you work on is built from two basic connection patterns: **series** and **parallel**.
Understanding them explains why fixtures behave the way they do, and it is the starting point for the
Troubleshooting Methodology course.

## Series Circuits

In a **series circuit**, components are connected end to end, forming **one path** for current.

**Rules for series circuits:**

| Quantity | Rule |
|---|---|
| Current | The **same** through every component |
| Resistance | Total = R1 + R2 + R3 ... |
| Voltage | Divides among the components; the drops add up to the source voltage |
| If one part opens | **Everything stops** (the only path is broken) |

### Example 1: Three Equal Resistors
Three 40 Ω resistors in series on 120 V:
- Total R = 40 + 40 + 40 = 120 Ω
- Current I = 120 V ÷ 120 Ω = **1 A** (the same through all three)
- Voltage across each = 1 A × 40 Ω = **40 V** (40 + 40 + 40 = 120 V)

### Example 2: Unequal Resistors
A 20 Ω and a 100 Ω resistor in series on 120 V:
- Total R = 20 + 100 = 120 Ω
- Current = 120 ÷ 120 = **1 A**
- Voltage across the 20 Ω = 1 × 20 = **20 V**; across the 100 Ω = 1 × 100 = **100 V**

The **larger resistance gets the larger share of the voltage.** Remember this; it explains why an
open neutral can push dangerous overvoltage onto a small load (Lesson 11).

### Example 3: A String of Holiday Lights
Fifty identical miniature lamps are wired in series on 120 V. Each lamp gets 120 ÷ 50 = **2.4 V**.
If one lamp's filament breaks, the whole string goes dark, unless the lamps have built-in shunts that
close when a filament fails.

### Where You See Series Connections in Lighting

- **Switches, fuses, breakers and thermal protectors** are in series with the loads they control or
  protect. That is why opening a switch turns off the light.
- **Lamps on many two-lamp rapid-start and programmed-start fluorescent ballasts** are wired in series:
  when one lamp fails, both go out (or glow dimly).
- **Old T12 magnetic ballasts** in two-lamp fixtures commonly ran the lamps in series.
- **LEDs on a board** are usually wired in series strings, so one failed LED can darken a whole string
  or section of the board.
- **Historic series street-lighting circuits** ran many lamps in series from a constant-current
  transformer at thousands of volts. If you ever find a fixture on one of these old systems, do not
  touch it: stop and call your supervisor.

## Parallel Circuits

In a **parallel circuit**, each component is connected directly across the source, forming **multiple
paths** (branches).

**Rules for parallel circuits:**

| Quantity | Rule |
|---|---|
| Voltage | The **same** across every branch (equal to the source) |
| Current | Total = I1 + I2 + I3 ... (branch currents add) |
| Resistance | Total is **less than** the smallest branch resistance |
| If one branch opens | The **other branches keep working** |

### Example 4: Fixtures on a Branch Circuit
Three fixtures each drawing 0.5 A are connected in parallel on a 120 V circuit:
- Voltage across each fixture = **120 V**
- Total current = 0.5 + 0.5 + 0.5 = **1.5 A**
- If one fixture fails open, the other two still have 120 V and still draw 0.5 A each; the total
  becomes **1.0 A**.

### Example 5: Parallel Resistance
- **Two equal resistances** in parallel: total = half of one. Two 240 Ω lamps: 240 ÷ 2 = **120 Ω**.
- **Any number of equal resistances:** divide one by how many. Four 240 Ω lamps: 240 ÷ 4 = **60 Ω**.
- **Different values:** 1/RT = 1/R1 + 1/R2 + 1/R3. For 120 Ω and 240 Ω:
  1/RT = 1/120 + 1/240 = 2/240 + 1/240 = 3/240, so RT = 240 ÷ 3 = **80 Ω** (less than 120 Ω, the
  smaller of the two).
- Check with currents: at 120 V, 120 ÷ 120 = 1 A and 120 ÷ 240 = 0.5 A, total 1.5 A. And 120 V ÷
  80 Ω = 1.5 A. It matches.

**Why total resistance goes down:** every branch you add is another path for current. More paths means
easier flow overall, the same way opening more checkout lanes lets more customers through.

### Where You See Parallel Connections in Lighting

- **Fixtures on a branch circuit** are connected in parallel. Each gets full circuit voltage, and one
  burned-out fixture does not turn off the others.
- **Lamps on instant-start fluorescent ballasts** are usually wired in parallel, so one lamp failing does
  not turn off the others.
- **Receptacles** on a circuit are in parallel.
- **LED strings** on a board are often several series strings connected in parallel.

> **Safety:** Because fixtures are in parallel, each one you add **increases the total current** on the
> circuit. Adding fixtures without approval can overload the circuit, cause nuisance tripping and
> overheat wiring.

## Why Buildings Wire Lighting in Parallel

| Reason | Explanation |
|---|---|
| Every fixture gets full voltage | Each fixture is designed for 120 V or 277 V and gets exactly that |
| One failure does not darken the rest | A failed fixture opens only its own branch |
| Fixtures can be different sizes | A 40 W and a 100 W fixture can share a circuit; each draws its own current |
| Fixtures can be added or removed | The others are unaffected (within the circuit's capacity) |

If fixtures were wired in series, the voltage would be split among them, every fixture would need to be
identical, and one failure would darken the whole room.

## Series-Parallel Combinations

Real systems combine both. A typical lighting branch circuit has a **breaker and a switch in series**,
feeding **several fixtures in parallel**, and inside each LED fixture the driver feeds LED chips that
may be **series strings connected in parallel**.

When you look at any circuit, ask: "Is everything on this path, or does the path split?" Anything every
fixture's current must pass through (breaker, switch, contactor, a shared splice, the shared neutral) is
in series with all of them. Anything that only one fixture's current passes through is in that
fixture's branch.

## Using This in the Field

| Symptom | Likely connection clue |
|---|---|
| One lamp out, others in the fixture working | Parallel lamp wiring; check that lamp and socket first |
| Two lamps out together in one fixture | Series-wired lamp pair or a ballast failure |
| A whole row of fixtures out | Problem upstream, in series with all of them (breaker, switch, sensor, contactor or shared wiring) |
| One fixture out, rest of the row working | Problem in that fixture's branch (lamp, ballast, driver or its connection) |
| Part of an LED board dark | One series string open (failed LED or connection) |

This "where is the problem in the circuit?" thinking is the foundation of troubleshooting.

## Practice Problems

1. Two 60 Ω resistors in series on 120 V. Find the total resistance, the current and the voltage
   across each.
2. Four fixtures in parallel on 277 V draw 0.2 A each. Find the total current. What happens to the
   total if one fails open?
3. Three 360 Ω lamps in parallel. Find the total resistance.
4. A two-lamp fluorescent fixture has both lamps dark. You replace one lamp and nothing changes. What
   two possibilities should you consider?

**Answers:** (1) 120 Ω; 1 A; 60 V each. (2) 0.8 A; it drops to 0.6 A and the other three stay lit.
(3) 360 ÷ 3 = 120 Ω. (4) The other lamp may also be bad (series-wired lamps both go out), or the
ballast (or its connection) has failed. Try a known-good pair of lamps before condemning the ballast.

> **Think ahead:** You are sent to a store where "half the aisle lights are out." Before leaving the shop,
> think through what you might find. If the dark fixtures are all on one circuit, the problem is
> probably upstream (in series with all of them), so plan for breaker, switch, contactor or wiring
> problems and the people you may need (a qualified person for readings, an electrician for the panel).
> If the dark fixtures are scattered, plan for lamps, ballasts or drivers. What parts would you bring
> for each case?

## Key Takeaways
- Series: one path, same current everywhere, voltages divide and add up to the source, and one open stops everything.
- In series, the larger resistance gets the larger share of the voltage.
- Parallel: multiple paths, same voltage across each, currents add, total resistance is less than the smallest branch.
- Fixtures on a branch circuit are in parallel; switches, breakers and fuses are in series with the loads they control.
- Older two-lamp rapid-start and programmed-start ballasts often run lamps in series, so both go out together.
- Use the pattern of what is out (one lamp, one fixture, a whole row) to locate the problem.
