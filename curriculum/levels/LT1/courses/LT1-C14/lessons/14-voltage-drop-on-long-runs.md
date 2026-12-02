---
title: "Voltage Drop on Long Runs"
minutes: 50
video:
video_suggestion: >
  In a large parking lot at night, a trainer walks from the electrical room to the last pole on a
  long circuit, counting off the distance. A qualified technician, in proper PPE, reads the voltage at
  the panel and then at the last pole's fixture with the lights on, and the trainer writes both
  numbers on a clipboard. Back at the truck, she works the same drop with Ohm's law and the wire
  resistance table, then shows how the answer changes with larger wire and with 277 V instead of
  120 V.
---

## Wire Has Resistance, So It Uses Up Voltage

In Lesson 4 you saw that even copper wire has some resistance: about 1.9 Ω per 1,000 feet for 12 AWG.
When current flows through that resistance, Ohm's law says some voltage is used up in the wire itself:

> **Voltage drop = current × wire resistance**  (VD = I × R)

The voltage that is "dropped" in the wire never reaches the fixtures. On a short run it is a volt or
two and does not matter. On a long run, such as a parking lot, a warehouse aisle or a long corridor, it
can be large enough to cause problems.

## The Round Trip Counts

Current flows **out on the hot and back on the neutral**. Both wires have resistance, so you count the
length **twice**: a fixture 250 feet from the panel has 500 feet of wire in its circuit.

## Worked Example 1: A 120 V Circuit

A 120 V lighting circuit uses 12 AWG copper. The fixtures are at the end of a 250-foot run and draw a
total of 10 A.

1. Wire length, round trip: 250 × 2 = **500 ft**.
2. Wire resistance: 12 AWG is about 1.9 Ω per 1,000 ft, so 500 ft is 1.9 × 0.5 = **0.95 Ω**.
3. Voltage drop: VD = I × R = 10 × 0.95 = **9.5 V**.
4. Voltage at the fixtures: 120 − 9.5 = **110.5 V**.
5. Percent drop: 9.5 ÷ 120 = **7.9%**.

That is far more than the recommended limit.

## How Much Drop Is Too Much?

An informational note in the NEC recommends sizing branch circuits so voltage drop is **no more than
about 3%** to the farthest outlet, and no more than **5%** for the feeder and branch circuit combined.
It is a recommendation for good performance (energy codes and project specifications often make it
mandatory). At this level, you do not size circuits, but you need to recognize the problem.

| Nominal | 3% of nominal | Voltage at the end with 3% drop |
|---|---|---|
| 120 V | 3.6 V | about 116 V |
| 277 V | 8.3 V | about 269 V |

## Symptoms of Too Much Voltage Drop

- **LED drivers** flickering, dropping out or failing early, especially near the bottom of their input
  range.
- **HID lamps** slow to start, cycling on and off, or dim.
- **Fluorescent lamps** slow or failing to start, especially in cold weather.
- **The last fixtures** on a run behaving differently from the first ones.
- Readings at the end of the run much lower than at the panel, **with the lights on**.

## Three Ways to Reduce Voltage Drop

Look at VD = I × R. You can lower the drop by lowering the current or lowering the resistance.

### 1. Larger wire (lower resistance)
Same circuit as Example 1 with 10 AWG (about 1.2 Ω per 1,000 ft):
- R = 1.2 × 0.5 = 0.6 Ω; VD = 10 × 0.6 = **6 V** (5%).

With 8 AWG (about 0.76 Ω per 1,000 ft):
- R = 0.76 × 0.5 = 0.38 Ω; VD = 10 × 0.38 = **3.8 V** (3.2%).

### 2. Higher voltage (less current for the same watts)
The same 1,200 W of lighting at 277 V draws only 1,200 ÷ 277 ≈ **4.3 A** instead of 10 A.
- On the original 12 AWG: VD = 4.3 × 0.95 ≈ **4.1 V**, which is 4.1 ÷ 277 ≈ **1.5%**.

Higher voltage lowers the current **and** makes each volt of drop a smaller percentage. That is another
big reason commercial and site lighting runs at 277 V or 480 V.

### 3. Less load (lower current)
LED retrofits often cut the current on a long circuit by half or more, which cuts the voltage drop by
the same amount. Old parking-lot circuits that struggled with HID often behave much better after an
LED upgrade.

## Worked Example 2: A Parking-Lot Circuit at 277 V

A 277 V parking-lot circuit runs 400 feet to the last pole on 10 AWG copper. The fixtures on the circuit
draw a total of 8 A. (To keep it simple, treat all the load as being at the end; real calculations
account for poles spread along the run, which gives a smaller drop.)

1. Round trip: 400 × 2 = 800 ft.
2. R = 1.2 × 0.8 = **0.96 Ω**.
3. VD = 8 × 0.96 ≈ **7.7 V**.
4. Percent: 7.7 ÷ 277 ≈ **2.8%**, just under 3%.

The Electrical Fundamentals II course teaches the standard voltage-drop formula designers use; it gives
nearly the same answers as this Ohm's law method.

## Measuring Voltage Drop in the Field

Voltage drop is measured, not guessed:

1. With the circuit **loaded** (lights on), a qualified person measures voltage at the panel (or the
   first fixture) and at the farthest fixture, at about the same time.
2. The difference is the voltage drop.
3. A circuit that reads fine with the lights off can be well below normal with them on, because with
   no current there is no drop.

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

> **Safety:** Measuring at a panel and at an energized pole base is energized work, often at 277 V or
> 480 V, outdoors and sometimes in wet conditions. Wear the PPE required, use a CAT-rated meter verified
> on a known source before and after, and work under your lead's direction.

## Loose Connections Look Like Voltage Drop

A single loose or corroded splice adds resistance, and current through it drops voltage at that point,
exactly like a long wire, except all the heat is in one spot. If voltage at a fixture is low but the run
is short, suspect a bad connection (in a junction box, pole base or splice kit) before blaming the wire
size.

> **Think ahead:** A customer reports that the last three poles on a long row "flicker and go out every
> night." Before you go, list what you will check and in what order, who will take the voltage readings
> at the panel and at the last pole, what you need for pole-base work (lift, handhole tools, splice kits,
> fuses), and how you will report a voltage-drop problem that needs an electrician or a designer.

## Key Takeaways
- Wire resistance uses up voltage: VD = I × R, counting the round-trip length of wire.
- The NEC recommends about 3% maximum drop on a branch circuit and 5% total; at 120 V, 3% is only 3.6 V.
- Too much drop causes flicker, dropouts, hard starting and early driver failure at the end of long runs.
- Larger wire, higher voltage and lower load all reduce voltage drop; 277 V helps twice.
- Measure drop under load at the panel and the farthest fixture (qualified persons only).
- A loose connection produces local voltage drop and heat; suspect it when the run is short.
