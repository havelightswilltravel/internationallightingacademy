---
title: "Reading Simple Wiring Diagrams, Ballast and Driver Labels"
minutes: 70
video:
video_suggestion: >
  Close-up camera on three real labels: a two-lamp instant-start fluorescent ballast, a dimmable
  constant-current LED driver and an emergency LED driver. A trainer reads each section aloud,
  traces each wire color on the label's diagram with a pen, and then matches the leads on the actual
  part in her hand. Then she sketches a simple schematic of a switched troffer circuit on a
  whiteboard using standard symbols, and the trainee identifies each symbol and the path of current.
---

## Why Labels and Diagrams Matter

Every ballast and driver comes with a label that tells you exactly how it must be connected. Wiring a
replacement "the way the old one was" is how mistakes get copied. Wiring it **to the label of the part
in your hand** is how it is done right. This lesson teaches you to read the symbols, labels and diagrams
you will use most.

## Common Schematic Symbols

A **schematic** is a simplified drawing of a circuit, using symbols instead of pictures. Lines are
wires; where lines cross with a dot, they are connected; where they cross without a dot, they are not.

| Symbol (described) | Component |
|---|---|
| Long and short parallel lines | Battery or DC source (long line is +) |
| A circle with a sine-wave squiggle | AC source |
| A zigzag line, or a small rectangle | Resistor |
| A circle with an X inside | Lamp |
| A line with a hinged break that can lift | Switch (shown open or closed) |
| A small rectangle or S-curve in the line | Fuse |
| A switch symbol with a curved line, or a labeled box | Circuit breaker |
| Two coils side by side with lines between | Transformer |
| Two parallel short lines (one may be curved) | Capacitor (µF) |
| A triangle pointing at a bar, with small arrows coming out | LED (current flows in the triangle's direction) |
| Three horizontal lines getting shorter, stacked | Ground (earth or equipment ground) |
| A coil symbol labeled with a letter, with contacts labeled the same letter | Relay or contactor (coil and its contacts) |

Diagrams on ballasts and drivers often use simplified pictures instead of strict symbols: a box for the
ballast, lines for leads with the color printed next to them, and lamp outlines.

## Reading a Simple Circuit Diagram

Picture this schematic of a switched lighting circuit: an **AC source**, then a **breaker** symbol, then a
**switch**, then two **lamps** side by side, each connected between the switch leg and the return line,
and a line back to the source.

Ask yourself:
1. **Where is the source?** Start there.
2. **What is in series with everything?** The breaker and switch: if either opens, both lamps go out.
3. **What is in parallel?** The two lamps: each connects across the same two lines.
4. **Where does current return?** The line from the lamps back to the source (the neutral).

That four-question habit works on every diagram you will see.

## Reading a Ballast Label

A typical electronic fluorescent ballast label includes:

| Section | What it tells you | Why it matters |
|---|---|---|
| **Input voltage** | 120 V, 277 V or 120-277 V | Must match the **measured** circuit voltage |
| **Frequency** | 50/60 Hz | 60 Hz in North America |
| **Input current and input watts** | For each voltage and lamp combination | Use these for circuit loading |
| **Lamp type and quantity** | For example, (2) F32T8 | The ballast is built for these lamps only |
| **Starting method** | Instant start, rapid start or programmed start | Affects socket type and lamp life |
| **Ballast factor (BF)** | For example, 0.88 (normal), 0.77 (low), 1.18 (high) | How much light the lamps make compared with rated |
| **Wiring diagram** | Lead colors and where each goes | How to connect it |
| **Sound rating, temperature, class** | Sound rating (A is quietest), minimum starting temperature, Class P (thermal protection) | Whether it fits the location |

### Lead Colors on Ballasts
- **Black:** line (hot) input. **White:** neutral input. Some 120-277 V ballasts have a single black
  lead for any voltage in their range; some older ballasts had separate leads for 120 V and 277 V.
  Cap and tuck any unused lead exactly as the label shows.
- **Lamp leads:** often **red, blue and yellow**, in pairs. On many instant-start ballasts, one color
  (often red) goes to the lamp holders at one end, and another color (often blue) goes to the other end,
  one lead per lamp. Colors and arrangements **vary by manufacturer**, so always follow the label.

### Sockets Must Match the Starting Method
- **Instant-start** ballasts use **shunted** sockets (the two contacts in each socket are connected
  together).
- **Rapid-start** and **programmed-start** ballasts need **non-shunted** sockets (the two contacts
  are separate, so the lamp cathodes can be heated).

Putting a programmed-start ballast on shunted sockets shorts the cathode-heating circuit, and the
lamps will not start properly or the ballast can be damaged.

## Reading an LED Driver Label

| Section | Example | What it tells you |
|---|---|---|
| **Input** | 120-277 V AC, 50/60 Hz, 0.40 A max | Supply voltage range and maximum input current |
| **Output type** | Constant current | Drives a set current; voltage floats |
| **Output current** | 700 mA (or adjustable, for example 350-1,050 mA) | Must match what the LED board needs |
| **Output voltage range** | 25-42 V DC | The LED load must fall within this range |
| **Output power** | 40 W max | Do not exceed it |
| **Class 2** | "Class 2 output" | The output is limited in voltage and power, which reduces shock and fire risk on the LED side |
| **Dimming** | 0-10 V | The type of dimming control it accepts |
| **Wiring diagram** | Lead colors | How to connect it |

### Lead Colors on LED Drivers (Common Conventions)
| Lead | Common color | Connects to |
|---|---|---|
| Line (hot) input | Black | Supply hot |
| Neutral input | White | Supply neutral |
| Ground | Green (or a ground screw on the case) | Fixture ground |
| LED + output | Red | LED board + |
| LED − output | Black or blue | LED board − |
| Dim + | Violet (purple) | 0-10 V control + |
| Dim − | Gray (sometimes pink) | 0-10 V control − |

> **Safety:** On 0-10 V drivers, the **gray** dimming lead is not a neutral, even though gray normally
> means neutral in building wiring. Connecting the supply neutral or hot to a dimming lead will destroy
> the driver and can energize the low-voltage control wiring. Read every lead on the label.

### Matching a Replacement Driver
A replacement driver must match:
1. **Input voltage** range covering the measured circuit voltage.
2. **Output type** (constant current or constant voltage).
3. **Output current** (or constant voltage value).
4. **Output voltage range** that covers the LED board's forward voltage.
5. **Wattage** at or above what the board needs.
6. **Dimming type**, if the fixture is dimmed.
7. **Physical size and mounting**, so it fits the fixture.

Remember our company's guide for failed LED drivers in common interior fixtures (troffers and
downlights): in most cases the whole fixture is replaced with one from the vehicle, not the driver. When
the fixture is specialized or decorative, gather photos and label information on both the driver and the
fixture and let the office decide.

## Emergency Driver and Ballast Labels

Emergency units add a battery and a second input. Their labels show:
- An **unswitched hot** lead (often a separate color, such as orange or a second black; check the label)
  that must connect ahead of any switch.
- A **switched hot** lead (if used) and the neutral.
- A **test switch and charging indicator** connection.
- The **battery connector**, often shipped disconnected; it is connected only after the unit is
  installed and powered as the instructions say.

Treat an emergency unit as having its own energy source: disconnect the battery before working on it.

## Type B LED Tube Labels

Type B (ballast-bypass) LED tubes are wired directly to line voltage at the sockets after the ballast is
removed. The tube and its instructions say whether it is:
- **Single-ended:** line and neutral both connect at **one end** of the tube. The sockets at that end
  must be **non-shunted**.
- **Double-ended:** line at one end, neutral at the other.

A converted fixture must get the **label supplied with the kit**, warning that it has been modified and
now takes only LED tubes. Putting a fluorescent lamp back into it later can cause a short or a shock.

> **Scope varies by state and city.** In some areas, converting a fixture to Type B LED tubes is treated
> as modifying the fixture, and local rules may limit who can do it. You follow the stricter of company
> policy and local rules; ask your supervisor if you are not sure.

## Before You Wire Anything

1. **Lock out and verify** the circuit dead (live-dead-live).
2. **Read the new part's label** completely, including the diagram.
3. **Compare** with the old part's label; note any differences (lead colors, sockets, voltage range).
4. **Photograph** the old wiring and label before disconnecting, if the site allows photos.
5. **Wire to the new part's label**, not to your memory of the old one.
6. **Cap unused leads** separately, as the label directs.
7. **Check every connection** with a tug test before closing the fixture.

> **Think ahead:** You are replacing a failed ballast in a two-lamp fixture. The new ballast in your
> truck is programmed-start; the old one is instant-start. Before you open the ceiling, what do you need
> to check and bring (sockets of the right type, lamps, connectors), and what will you do if the sockets
> in the fixture are the wrong type?

## Key Takeaways
- Use the four-question habit on any diagram: where is the source, what is in series, what is in parallel, where does current return.
- Ballast labels list voltage, lamps, starting method, ballast factor and lead colors; wire to the label of the part in your hand.
- Instant-start ballasts use shunted sockets; rapid- and programmed-start need non-shunted sockets.
- LED driver labels list input range, output type, current, voltage range, power, Class 2 and dimming leads; violet and gray are dimming leads, not neutral.
- Emergency units need an unswitched hot and have their own battery; disconnect it before working.
- Converted Type B fixtures need the kit label; single-ended tubes need non-shunted sockets.
