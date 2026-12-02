---
title: "Voltage, Current & Resistance"
minutes: 60
video:
video_suggestion: >
  A trainer uses a clear water demonstration (a raised tank for pressure, a flow meter for flow,
  and valves of different sizes for resistance) side by side with a battery, switch and lamp on a
  training board. Show a meter reading volts across the lamp, then the lamp's resistance with power
  removed. End with the trainer pointing out where the water picture breaks down: an open switch
  with voltage across it and no flow, and a capped pipe compared with an open outlet that does not
  "leak" electricity.
---

## The Three Basic Quantities

Every electrical circuit can be described with three quantities: **voltage**, **current** and
**resistance**. Learn them so well that you can explain them to a customer in one sentence each.

| Quantity | Plain meaning | Unit | Symbol |
|---|---|---|---|
| Voltage | The push | volt (V) | E or V |
| Current | The flow | ampere (A) | I |
| Resistance | The opposition to flow | ohm (Ω) | R |

## The Parts of a Circuit

A **circuit** is a complete path for current to flow from a source, through a load, and back to the
source.

| Part | Job | Lighting example |
|---|---|---|
| **Source** | Provides the push (voltage) | Utility transformer, panel, battery |
| **Conductors** | Carry current to and from the load | Copper branch-circuit wires |
| **Load** | Uses energy to do work | Lamp, ballast, LED driver |
| **Control** | Opens or closes the path | Switch, relay, occupancy sensor, photocell |
| **Protection** | Opens the circuit on overload or fault | Circuit breaker, fuse |

If the path is broken anywhere (an open switch, a broken wire, a burned-out lamp), current stops. That
is an **open circuit**. If current finds an unintended low-resistance path, such as a hot wire touching
a neutral or a grounded fixture housing, that is a **short circuit** or **ground fault**, and very high
current flows until the breaker trips. Lesson 12 covers faults in detail.

## Voltage (V)

**Voltage** is electrical pressure: the difference in electrical potential between two points. It is
what pushes current through a circuit.

- Unit: **volt (V)**. Symbol in formulas: **E** (for electromotive force) or **V**.
- Voltage is always measured **between two points**: hot to neutral, across a lamp, across a switch.
  There is no such thing as the voltage "of" one wire by itself; it is always compared with something.
- Voltage can be present when **no current flows**. A switched-off fixture still has voltage on its
  supply side, and an open switch has full voltage across its terminals.

**Water analogy:** voltage is like water pressure, the difference in pressure between two points in a
pipe. A taller water tower gives more pressure; a higher voltage gives more push.

## Current (I)

**Current** is the flow of electric charge through a conductor.

- Unit: **ampere (A)**, or "amp." Symbol: **I** (from the French *intensité*).
- 1 milliamp (mA) = 1/1,000 of an amp. LED driver outputs and body-shock currents are usually given in
  milliamps.
- Current flows only when there is a **complete circuit**.
- Current is what **heats wires, trips breakers and injures people**.

**Water analogy:** current is the rate of flow, like gallons per minute through the pipe.

## Resistance (R)

**Resistance** is opposition to current flow. Every material has some, even copper.

- Unit: **ohm (Ω)**. Symbol: **R**.
- More resistance means less current for the same voltage.
- Resistance is measured with a meter **only on de-energized** components. An ohmmeter supplies its own
  small test current from its battery; connecting it to a live circuit gives false readings and can
  damage the meter.

**Water analogy:** resistance is like a narrow pipe or a partly closed valve. A narrow, long or
clogged pipe lets less water through at the same pressure.

### What Affects Resistance

| Factor | Effect |
|---|---|
| Material | Copper and aluminum have low resistance; rubber, plastic, glass and dry fiberglass have very high resistance |
| Length | Longer wire = more resistance (double the length, double the resistance) |
| Cross-section (wire size) | Larger wire = less resistance. **Smaller AWG number = larger wire** (12 AWG is larger than 14 AWG) |
| Temperature | Most metals increase in resistance as they heat up. A hot incandescent filament has many times its cold resistance |
| Condition | Corrosion, loose terminals, nicked conductors and broken strands add resistance and create heat |

## Putting the Three Together

The three quantities are tied together. With the same resistance, more voltage pushes more current.
With the same voltage, more resistance means less current. Lesson 5 turns this into Ohm's law, the
most-used formula in electrical work. For now, get the feel of it:

| Change | What happens to current |
|---|---|
| Voltage goes up, resistance stays the same | Current goes **up** |
| Resistance goes up, voltage stays the same | Current goes **down** |
| Resistance drops to almost zero (a short) | Current goes **very high** until protection opens |
| Resistance becomes infinite (an open) | Current goes to **zero** |

## Where the Water Analogy Breaks Down

The water picture is useful, but it is only a picture. Knowing where it fails keeps you from wrong
conclusions, some of them dangerous.

| Water idea | Why electricity is different |
|---|---|
| An open pipe spills water | An open receptacle or a cut wire does **not** leak electricity into the room. Current needs a complete loop back to the source. But touch the open end and **you** can complete the loop |
| Water flows from high to low and stops | Electric current in a circuit flows in a continuous loop, out on the hot and back on the neutral |
| Water in a pipe moves along the pipe | In AC wiring, electrons only move back and forth in place; the energy is what travels |
| Water needs a pipe | High enough voltage can **jump through air** as an arc, especially across dirty or damp surfaces |
| A pipe is either full or empty | A wire is always "full" of free electrons; voltage is what makes them move |
| Pipe size is fixed | Resistance changes with temperature; a lamp filament or a hot connection behaves differently when warm |
| Your hand does not change the pipe | Your body is part of the circuit when you touch it, and your body's resistance changes with wet skin, sweat, cuts and contact area |

> **Safety:** The most dangerous water-analogy mistake is thinking "the switch is off, so nothing is
> flowing, so it is safe." No flow does not mean no voltage. An open switch, an open neutral or a
> fixture with a failed lamp can all have full voltage present with no current flowing, waiting for you
> to complete the loop.

## Conductors and Insulators

- **Conductors** let current flow easily: copper, aluminum, steel, water with dissolved minerals and
  **the human body**.
- **Insulators** resist current: thermoplastic wire insulation (such as THHN), rubber, glass, porcelain,
  dry fiberglass.

No insulator is perfect. Damaged, wet, dirty or overheated insulation can fail. That is why we inspect
cords, leads and ladders, and why wet skin and wet locations increase shock risk. A fiberglass ladder
coated with dirt and moisture is not the insulator a clean, dry one is.

> **Safety:** Your body's resistance drops sharply when your skin is wet or sweaty, or if the skin is
> broken. Lower resistance means more current through you at the same voltage. Lesson 5 works the
> numbers with Ohm's law.

## Loose Connections Cause Heat

A loose or corroded connection adds resistance at one small spot. Current flowing through that
resistance produces heat. Over time, the connection discolors, the insulation melts and it can start a
fire. When you see browned sockets, melted connectors or darkened wire insulation in a fixture, you are
seeing resistance heating.

Do not just replace the lamp and walk away. Report it, and fix or replace the damaged part (socket,
connector, wire) under the right procedure. The new lamp will fail again, or worse, if the bad
connection stays.

> **Think ahead:** You open a troffer to change lamps and find one socket browned and brittle. Before
> you touch anything, think it through: is the circuit locked out and verified? Do you have a
> replacement socket on the truck, or will this become a return trip? What else in this fixture, and
> in the other fixtures on this circuit, could be in the same condition? Plan the whole repair before
> you start, and tell the site contact what you found.

## Key Takeaways
- A circuit needs a source, conductors, a load and a complete path; controls and protection open the path.
- Voltage is the push (volts), current is the flow (amps), resistance is the opposition (ohms).
- Voltage is always measured between two points and can be present with no current flowing.
- Resistance rises with length and temperature and falls with larger wire; smaller AWG numbers mean larger wire.
- The water analogy helps but has limits: electricity needs a loop, can jump air as an arc, and you can become part of the loop.
- Loose or corroded connections create resistance and heat, a common cause of burned sockets and fires.
