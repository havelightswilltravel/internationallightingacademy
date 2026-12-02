---
title: "Ohm's Law With Lighting Examples"
minutes: 80
video:
video_suggestion: >
  Whiteboard session with a trainer and a trainee working lighting examples step by step with a
  calculator on camera: current through a heater element, the hot and cold resistance of an
  incandescent lamp (with a de-energized meter reading of a real lamp), shock current with dry and
  wet skin, and heat at a loose connection. The trainer draws the Ohm's law circle, and the trainee
  works the last two examples on their own before the answer is shown.
---

## The Most-Used Formula in Electrical Work

**Ohm's law** describes how voltage, current and resistance relate:

> **E = I × R**  (Voltage = Current × Resistance)

Rearranged, it answers any one of the three when you know the other two:

| To find | Formula | In words |
|---|---|---|
| Voltage (E) | E = I × R | Volts = amps times ohms |
| Current (I) | I = E ÷ R | Amps = volts divided by ohms |
| Resistance (R) | R = E ÷ I | Ohms = volts divided by amps |

**Memory aid:** draw a circle and split it with a horizontal line. Put **E** on top. Split the bottom
half into **I** and **R**. Cover the letter you want to find; what is left is the formula. Cover E and
you see I next to R (multiply). Cover I and you see E over R (divide).

### How to Work Any Problem

1. **Write down what you know**, with units (E = 120 V, R = 24 Ω).
2. **Write down what you are looking for** (I = ?).
3. **Pick the formula** that has the unknown alone on one side.
4. **Put in the numbers** and calculate.
5. **Check that the answer makes sense.** A 120 V lamp drawing 300 A does not make sense; go back and
   look for a mistake (often milliamps versus amps, or kilohms versus ohms).

## Example 1: A Resistive Heater Element

A 120 V circuit feeds a resistive heating element of 24 Ω. What current flows?

- Know: E = 120 V, R = 24 Ω. Find: I.
- I = E ÷ R = 120 ÷ 24 = **5 A**.

## Example 2: Finding Resistance From a Label

An incandescent lamp operating at 120 V draws 0.5 A. What is its resistance while lit?

- R = E ÷ I = 120 ÷ 0.5 = **240 Ω**.

(This lamp uses 120 × 0.5 = 60 W. You will learn the power formula in the next lesson.)

## Example 3: Why a Lamp's Cold Resistance Reads Low

A 100 W, 120 V incandescent lamp has a **hot** resistance of 144 Ω while lit. If you measure the same
lamp with an ohmmeter while it is cold and unpowered, you might read only about 10 Ω.

Why the difference? A tungsten filament's resistance rises enormously as it heats to over 2,000°C. That
has two real effects:

- When the lamp is first switched on, the cold filament lets a large **inrush** current flow for a
  split second: I = 120 ÷ 10 = **12 A**, compared with I = 120 ÷ 144 ≈ **0.83 A** once hot.
- That inrush is why incandescent lamps usually fail at the moment they are switched on.

**Field lesson:** a low ohm reading on a cold lamp (a few ohms to a few tens of ohms) means the
filament is intact. **OL** (open) means it is broken. Do not expect a cold reading to match the value
you calculate from the lamp's watts.

## Example 4: Shock Current, Dry Skin and Wet Skin

Body resistance varies hugely. Suppose hand-to-foot body resistance is about 100,000 Ω with dry
skin, and drops to about 1,000 Ω when the skin is wet, sweaty or broken (actual values vary widely).

| Condition | Calculation at 120 V | Current |
|---|---|---|
| Dry skin | 120 ÷ 100,000 | 0.0012 A = **1.2 mA** (a tingle) |
| Wet skin | 120 ÷ 1,000 | 0.12 A = **120 mA** (potentially fatal) |

Same voltage, 100 times the current. At 277 V, the wet-skin current would be about 277 ÷ 1,000 =
0.277 A = **277 mA**. Look back at the shock table in Lesson 1: that is deep in the range where breathing
can stop and the heart can fail. This is why wet locations, sweat and 277 V lighting demand respect.

## Example 5: Voltage Drop in a Wire

A run of 12 AWG copper wire to a fixture and back has a total resistance of 0.4 Ω. The fixtures on the
circuit draw 10 A. How many volts are "lost" in the wire?

- E = I × R = 10 × 0.4 = **4 V**.

On a 120 V circuit, the fixtures receive only about 116 V. Lesson 14 shows how this grows on long runs.

## Example 6: Heat at a Loose Connection

A loose, corroded splice has a resistance of 0.2 Ω (a good splice is close to 0 Ω). It carries 10 A.

- Voltage across the bad splice: E = I × R = 10 × 0.2 = **2 V**.
- Heat produced at that one spot: P = I × I × R = 10 × 10 × 0.2 = **20 W** (the power formula from the
  next lesson).

Twenty watts concentrated in a splice the size of your fingertip is about what a small soldering iron
uses. Over weeks it browns the insulation, softens the connector and can start a fire. Notice that the
heat rises with the **square** of current: at 20 A, the same bad splice would make 20 × 20 × 0.2 =
**80 W** of heat.

## Example 7: A Low-Voltage Lamp

A 12 V landscape lamp has a hot resistance of 7.2 Ω. What current does it draw?

- I = E ÷ R = 12 ÷ 7.2 ≈ **1.67 A**.

Low voltage does not mean low current. Low-voltage lighting often draws **more** current than line
voltage lighting of the same wattage, which is why low-voltage runs need heavier wire than you might
expect.

## Example 8: Reading Continuity Results With Ohm's Law Thinking

With power **off** and verified dead, you test parts with an ohmmeter:

| Reading | What it means |
|---|---|
| Near 0 Ω | A continuous path (closed switch, good fuse, intact wire) |
| A specific value (for example, a lamp filament at about 10 Ω cold) | The part is intact and has resistance |
| OL (over limit) | An open: no path (blown fuse, broken filament, failed switch) |

## When Ohm's Law Does Not Apply Directly

Ohm's law is exact for **resistive** loads such as incandescent lamps and heater elements. It is still
true at every point in every circuit, but it does **not** let you predict the current of electronic and
magnetic equipment from a single resistance reading.

- An **LED driver** or **electronic ballast** is not a resistor. Its circuits draw whatever current
  they need to deliver their rated power. You cannot measure a driver's input with an ohmmeter and
  calculate its current.
- A **magnetic ballast** or **transformer** coil reads only a few ohms on an ohmmeter, but on AC it
  draws much less current than that reading suggests, because the coil's magnetic effect opposes AC
  current. (Electrical Fundamentals II introduces this.)

For those loads, use the **input current or input watts on the label** (next lesson).

> **Safety:** Ohm's law explains why lockout comes first. Your body's resistance is not something you
> control on a hot day in an attic. The only way to make the current through you zero is to make the
> voltage zero: lock it out and verify it dead.

## Practice Problems

Work these before looking at the answers.

1. A heating element has 12 Ω of resistance on 120 V. Find the current.
2. A lamp draws 0.25 A on 120 V. Find its hot resistance.
3. 2 A flows through a 60 Ω resistor. Find the voltage across it.
4. A 24 V lamp has a hot resistance of 12 Ω. Find the current.
5. A splice with 0.1 Ω of resistance carries 16 A. Find the voltage across the splice.
6. Using 1,000 Ω for wet skin, find the shock current at 480 V.

**Answers:** (1) 120 ÷ 12 = 10 A. (2) 120 ÷ 0.25 = 480 Ω. (3) 2 × 60 = 120 V. (4) 24 ÷ 12 = 2 A.
(5) 16 × 0.1 = 1.6 V. (6) 480 ÷ 1,000 = 0.48 A = 480 mA, far into the deadly range.

> **Think ahead:** A customer complains that one fixture "gets really hot near the wires." Using what
> you learned in Example 6, what do you expect to find, and what do you need to bring to fix it
> (connectors, wire, a replacement whip, a lockout kit)? What will you check on the neighboring
> fixtures while you are there?

## Key Takeaways
- Ohm's law: E = I × R, I = E ÷ R, R = E ÷ I. Write what you know, pick the formula and check that the answer makes sense.
- Lower body resistance (wet skin) means much higher shock current at the same voltage; at 277 V wet-skin current can exceed 250 mA.
- A cold incandescent filament has far lower resistance than when hot, causing inrush current at switch-on.
- Small resistances at bad connections produce real heat, and the heat rises with the square of current.
- Ohm's law is exact for resistive loads; for drivers and ballasts, use the label's input current or watts.
