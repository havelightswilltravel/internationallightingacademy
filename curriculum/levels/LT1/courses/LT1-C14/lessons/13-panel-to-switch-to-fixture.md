---
title: "From Panel to Switch to Fixture: How a Lighting Circuit Flows"
minutes: 65
video:
video_suggestion: >
  Starting at a closed panelboard, the camera follows one lighting circuit through a building: the
  breaker, the home run in conduit, a junction box above the ceiling, the wall switch, the switch leg
  back up to the first troffer, and the daisy-chain to the next fixtures. A trainer narrates each
  stop and holds up the matching part on a de-energized training board. Then the same circuit is
  shown with a three-way switch pair, an occupancy sensor and a contactor on a time clock, with the
  line and load terminals labeled on each device.
---

## Following the Current

Every lighting call is easier when you can picture the whole circuit, from the panel to the last fixture
and back. In this lesson you follow one typical commercial lighting circuit, stop by stop.

## Stop 1: The Panelboard and Breaker

The **panelboard** distributes power to many branch circuits. Each **branch-circuit breaker** connects
to one phase bus (A, B or C on a three-phase panel) and feeds one circuit. The panel's **neutral bar**
collects all the neutrals, and the **ground bar** collects all the equipment grounds.

The **panel schedule** (the directory on the door) is supposed to say what each breaker feeds. Treat it
as a starting point only. Schedules are often wrong.

## Stop 2: The Home Run

The **home run** is the run of wire from the panel to the first box in the circuit. It carries the hot
(from the breaker), the neutral (from the neutral bar) and the ground (from the ground bar, or the metal
conduit itself in some installations).

## Stop 3: Junction Boxes

Above the ceiling, the circuit passes through **junction boxes**, where wires are spliced to branch off
to switches and fixtures. Junction boxes must stay accessible and must have covers. A box may contain
splices for more than one circuit, which is one way a shared neutral or a second circuit can surprise
you.

## Stop 4: The Switch

A single-pole switch is wired **in series** with the hot:

- The **line** side of the switch receives the hot from the panel.
- The **load** side sends the switched hot, called the **switch leg**, to the fixtures.
- The neutral does **not** go through the switch. It goes straight from the panel to the fixtures (in
  some boxes the neutral is just spliced through, and newer codes often require a neutral in the switch
  box for electronic controls).

When the switch is off, the switch leg and the fixtures have no voltage to neutral, but the **line side
of the switch is still hot**, and so is everything upstream.

### Switch Loops
Sometimes the power goes to the fixture box first, and a two-wire cable runs down to the switch and
back. In that cable, the white wire may be used as a **hot** (it should be re-marked with black or
colored tape). This is a common place to find a white wire that is not a neutral.

### Three-Way Switches
To control lights from two locations, two **three-way switches** are used. Each has a **common**
terminal and two **traveler** terminals. The two travelers run between the switches. The hot comes in to
the common of the first switch; the switch leg leaves from the common of the second. Flipping either
switch changes which traveler carries the current, turning the lights on or off. If one three-way
switch fails, the lights may work from only one location or only in certain switch positions.

## Stop 5: The Fixtures

The switch leg and the neutral arrive at the first fixture. From there the circuit is **daisy-chained**
to the next fixtures, each connected **in parallel**: every fixture's hot lead to the switch leg, every
neutral to the neutral, every ground to the ground.

Inside each fixture, the supply connects to the **ballast or driver** (or directly to the socket for an
incandescent fixture), and then to the lamps or LED boards.

## Stop 6: Back to the Source

Current returns from each fixture on the **neutral**, back through the junction boxes, to the neutral bar
in the panel, and back to the transformer. The **equipment ground** runs alongside the whole way,
carrying nothing unless there is a fault.

## The Whole Path in One Table

| Stop | Part | Connected in | Fails how |
|---|---|---|---|
| 1 | Breaker | Series with everything | Trips, or fails open |
| 2 | Home run | Series with everything | Damaged, loose at panel |
| 3 | Junction box splices | Series with everything downstream | Loose or burned splice |
| 4 | Switch | Series with its fixtures | Fails open or welded closed |
| 5 | Each fixture | Parallel with the others | Lamp, ballast, driver, socket, whip |
| 6 | Neutral return | Series with everything | Loose neutral splice (dangerous) |

## Lighting Controls Along the Path

Commercial lighting usually has more than a wall switch. Each control is still just a device that opens
or closes the path, and each one has a **line** side and a **load** side.

| Control | What it does | Where it sits |
|---|---|---|
| **Occupancy / vacancy sensor** | Turns lights on or off based on motion | In place of, or along with, the switch |
| **Photocell** | Turns outdoor lights on at dusk, off at dawn | On the fixture, the pole or a building wall |
| **Time clock** | Turns lights on and off on a schedule | Usually controls a contactor |
| **Relay** | A small electrically controlled switch | Lighting control panels, sensor power packs |
| **Contactor** | A heavy-duty relay: a small control current energizes its **coil**, which closes **contacts** that carry the lighting load | Near the panel; switches whole groups of circuits, such as a parking lot |

The contactor idea matters for troubleshooting. A contactor has two separate circuits: the **coil
circuit** (fed through the time clock or photocell) and the **load circuit** (the lights). If the lights
are out, the problem may be in either one.

> **Tip:** When a control device is wired with line and load reversed, it may not work, may stay
> energized when "off," or may be damaged. Several of our company's troubleshooting procedures start by
> confirming line and load are on the correct terminals.

## Unswitched Feeds: Emergency and Night Lights

Some fixtures need power that a switch does not interrupt:
- An **emergency ballast or driver** needs an **unswitched hot** from the same circuit as the normal
  lighting, so it can sense a power outage (and not mistake a switch turned off for an outage). It
  also charges its battery from this feed.
- **Night lights** and **egress lights** may be on unswitched circuits so they stay on all the time.

So one fixture can have **two hots**: a switched one and an unswitched one. Turning off the wall switch
does not make that fixture dead.

> **Safety:** A fixture can be fed by more than one source: a switched hot, an unswitched hot, a second
> circuit, an emergency circuit or an internal battery. Before you work, identify every source, lock out
> every breaker involved and verify absence of voltage on every conductor.

## Tracing a Circuit on the Job

To find which breaker feeds a fixture:
1. Check the panel schedule (a clue, not proof).
2. Ask the site contact; they may know which circuits were changed.
3. With the right equipment and authorization, use a **circuit tracer** (a transmitter and a handheld
   receiver), following its instructions.
4. Turn off the suspected breaker and confirm the fixture goes dark, then **lock it out and verify
   absence of voltage** at the fixture with your meter. A dark fixture alone does not prove the circuit
   is dead.
5. Update the panel schedule or note it on the work order, as your company directs.

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

> **Think ahead:** You are sent to replace six troffers in a classroom that is on a three-way switch, with
> one troffer that has an emergency driver. Before you leave the shop, picture the circuit: how many hots
> may be in the ceiling, which breakers you may need to lock out, what you will verify at each fixture,
> and what parts you need (including a matching emergency driver or fixture). Who will you tell when the
> room is dark, and for how long?

## Key Takeaways
- A lighting circuit runs from the breaker, through the home run and junction boxes, to the switch, through the switch leg to fixtures in parallel, and back on the neutral.
- Switches and controls are in series with the hot; each has a line side (power in) and a load side (power out).
- The line side of an off switch is still hot, and in switch loops a white wire can be a hot.
- Three-way switches use travelers; contactors use a small coil circuit to switch a large load circuit.
- Emergency drivers need an unswitched hot, so one fixture can have more than one source; lock out every source and verify every conductor.
- Panel schedules are clues; confirm with lockout and verification using your meter.
