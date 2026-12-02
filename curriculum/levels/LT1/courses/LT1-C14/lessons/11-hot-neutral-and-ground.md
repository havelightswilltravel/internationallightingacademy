---
title: "Hot, Neutral and Ground: Each Wire's Job"
minutes: 60
video:
video_suggestion: >
  On a de-energized training board, a trainer traces the black hot, white neutral and green ground
  from a breaker through a switch to a fixture, using colored tape to mark each path. He then shows
  a board with two circuits sharing one neutral, turns off only one breaker, and (energized, behind a
  guard, in proper PPE) a qualified person clamps the shared neutral to show it still carries current.
  Close with a medium-base socket showing the shell and center contact, and why polarity matters.
---

## Three Wires, Three Jobs

A typical 120 V or 277 V lighting circuit has three conductors. Each has a different job, and knowing
the job tells you how the wire can hurt you.

| Wire | Proper name | Usual color | Job | Carries current |
|---|---|---|---|---|
| **Hot** | Ungrounded conductor | Black, red, blue (120/208 V); brown, orange, yellow (277/480 V) by common convention | Brings current from the breaker to the load | **Always**, when the load is on |
| **Neutral** | Grounded conductor | White or gray | Returns current from the load to the source | **Always**, when the load is on |
| **Ground** | Equipment grounding conductor (EGC) | Green, green with yellow stripe, or bare | Connects metal parts back to the source so a fault trips the breaker | **Only during a fault** |

Colors are a clue, not proof. Always measure.

## The Hot Conductor

The hot is the conductor with voltage relative to the neutral and to ground. Breakers, fuses and
switches go in the **hot**, so that turning them off removes voltage from the fixture.

The NEC requires that general-purpose switches open the ungrounded (hot) conductor. If someone has wired
a switch in the neutral instead, the fixture goes dark when the switch is off, but its socket and wires
**are still hot**. A lamp that is off is not proof that the fixture is safe.

## The Neutral: It Carries Current Too

The **neutral** is called "grounded" because it is connected to earth and to the grounding system back
at the service. That does **not** mean it is harmless.

- In normal operation, the neutral carries the **same current** as the hot (in a simple two-wire
  circuit). Current goes out on the hot and returns on the neutral.
- Measured to ground, a healthy neutral is usually at or near 0 V (a few volts is common under load).
  But if the neutral is **opened** while the load is on, the load side of the break can rise to **full
  circuit voltage**.

> **Safety:** Never open (unsplice) a neutral on a live circuit. If current is flowing, you become the
> connection that completes it, at full circuit voltage. Treat every neutral as a current-carrying
> conductor.

## The Equipment Ground: Only in a Fault

The **equipment grounding conductor** connects every metal fixture housing, box and raceway back to the
panel. Normally it carries no current. Its job comes when something goes wrong:

1. A hot wire rubs through its insulation and touches a metal fixture housing.
2. Without a ground, the housing sits at full circuit voltage, waiting for someone to touch it.
3. With a good ground, the fault current has a **low-resistance path** back to the source. Current
   rises very high, very fast, and the **breaker trips**, removing the voltage.

So the ground does not stop the fault. It makes the fault **large enough to trip the breaker** quickly,
and it keeps metal parts close to ground voltage while it does.

### Neutral and Ground Are Bonded in One Place

The neutral and the grounding system are **connected (bonded) together at the service equipment** (and
at the secondary of a separately derived system such as a building transformer), and nowhere else.
Downstream, in subpanels and fixtures, the neutral and ground must stay separate.

- If the neutral is wrongly tied to ground in a fixture or subpanel, normal neutral current flows on
  the grounding conductors, metal parts and raceways. That can shock people, confuse readings and
  defeat GFCIs.
- **Never use the ground wire as a neutral.** A fixture that "works" with its white wire on the ground
  is a hazard, not a fix.

### Why a Ground Rod Alone Does Not Trip the Breaker

The **grounding electrode** (ground rod) connects the system to earth for lightning and utility
surges. Earth is a poor conductor: a ground rod's resistance is commonly tens of ohms. A 120 V fault
through 25 Ω of earth gives about 120 ÷ 25 = 4.8 A, not nearly enough to trip a 20 A breaker. That is
why a pole light needs an **equipment grounding conductor run back to the panel**, not just a ground rod
at the base.

## Shared Neutrals: Why Your Neutral Can Be Live

Some buildings save wire by running two or three hot conductors that share **one neutral**. This is a
**multiwire branch circuit**. It is common in lighting, especially on three-phase systems.

### How It Works
Two 120 V circuits on different phases (say A and B) share one white neutral. Each hot's return current
travels on the same neutral. On a three-phase system, the currents from different phases partly cancel
in the neutral, so a balanced shared neutral can carry little current. When the loads are unequal, the
neutral carries the difference. Electronic drivers can add extra current on shared neutrals, so the
neutral can carry more than you might expect.

### Why It Is Dangerous
You turn off the breaker for **your** circuit (phase A). Your fixtures go dark. But:

- The **neutral still carries phase B's return current** from the other circuit.
- If you open that neutral splice, you interrupt phase B's current, and the conductor ends can show
  **full circuit voltage** between them. If your hands are the bridge, the current goes through you.
- A dark fixture on a dead hot does not mean a dead neutral.

The NEC requires the hots of a multiwire branch circuit to be disconnected together (a multi-pole
breaker or a handle tie), but older installations may not comply, and handle ties may have been removed.

> **Safety:** When a neutral is shared, lock out **every** circuit that shares it, not just yours, and
> verify absence of voltage on **every** conductor, including the neutral, before touching anything. If
> you find a shared neutral you did not expect, stop and get your supervisor, as taught in the
> Lockout/Tagout & Safe Relamping course.

### Open Shared Neutral: Overvoltage
On a **120/240 V single-phase** shared neutral, the two hots are 240 V apart. If the shared neutral
breaks, the loads on the two circuits end up **in series across 240 V** (Lesson 8). The voltage divides
by resistance, and the smaller load can be destroyed.

**Example:** a 600 W load (24 Ω) on one circuit and a 120 W load (120 Ω) on the other, simplified as
resistors.
- Total resistance in series: 24 + 120 = 144 Ω.
- Current: 240 ÷ 144 ≈ 1.67 A.
- Voltage across the 120 W load: 1.67 × 120 ≈ **200 V** (it should be 120 V).
- Voltage across the 600 W load: 1.67 × 24 ≈ **40 V**.

Symptoms of an open shared neutral: some lights very bright and burning out, others dim, drivers
failing on several circuits at once, and voltages changing as loads switch on and off. On three-phase
wye systems the effect is similar, with the voltage on each circuit shifting depending on the loads.
Report it immediately; an open neutral is a hazard.

## Polarity at the Socket

On a medium-base (household-style) screw socket:
- The **center contact** (the "eye") should connect to the **hot**.
- The **screw shell** should connect to the **neutral**.

If the fixture is wired backward (reversed polarity), the screw shell is hot. Anyone changing a lamp
can touch the hot metal threads. When replacing a socket or fixture, connect the **hot to the brass
or dark terminal** (center contact) and the **neutral to the silver or white terminal** (shell).

## Summary of the Three Wires

| Question | Hot | Neutral | Ground |
|---|---|---|---|
| Normally carries current? | Yes | Yes | No |
| Can shock you? | Yes | Yes, if opened under load or shared | Yes, if it is broken and a fault is present |
| Switched and protected? | Yes | No (never switched alone) | No |
| Bonded to the other? | No | Bonded to ground only at the service | Bonded to neutral only at the service |

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

The notice applies to the readings described in this lesson (neutral-to-ground voltage, clamp readings on
a shared neutral). At this level you watch, learn what the numbers mean and record them.

> **Safety check:** You are about to change a fixture on a circuit you locked out. In the junction box
> you find two black wires, a red wire and one white neutral splice. Name the hazard this suggests. What
> controls, in hierarchy order, do you need before you touch that neutral splice, and who do you call?

## Key Takeaways
- The hot brings current to the load and is the wire that is switched and protected.
- The neutral carries the same current back in normal operation and can be at full voltage when opened under load.
- The equipment ground carries current only during a fault, creating a low-resistance path that trips the breaker.
- Neutral and ground are bonded only at the service; never use a ground as a neutral.
- A shared neutral can carry current from other circuits after your breaker is off; lock out every circuit that shares it and verify every conductor.
- An open shared neutral can put loads in series and push damaging overvoltage onto the smaller load.
