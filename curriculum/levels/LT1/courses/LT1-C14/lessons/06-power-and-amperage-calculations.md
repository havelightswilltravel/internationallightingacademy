---
title: "Power: Watts, Volts and Amps"
minutes: 80
video:
video_suggestion: >
  A trainer holds up a universal-voltage LED troffer driver and reads its label on camera: input
  range 120-277 V, input current at 120 V and at 277 V, input watts. At a whiteboard he works
  "amps = watts divided by volts" for 120 W at 120 V, then the same fixture at 277 V, and explains
  why the current drops. Then he shows what happens on paper when a fixed-resistance 120 V
  incandescent lamp is put on 277 V, and finishes by working out how many fixtures fit on a 20 A
  circuit at 120 V and at 277 V.
---

## What Power Is

**Power** is the rate at which electrical energy is used, or converted into light, heat or motion.

- Unit: **watt (W)**. Symbol in formulas: **P**.
- 1 kilowatt (kW) = 1,000 W.
- A fixture's watts tell you how fast it uses energy. A 100 W fixture uses energy twice as fast as a
  50 W fixture.

Customers, designers and utilities all talk in watts, so you need to move easily between watts, volts
and amps.

## The Power Formula (Watt's Law)

> **P = E × I**  (Watts = Volts × Amps)

Rearranged:

| To find | Formula | In words |
|---|---|---|
| Power (P) | P = E × I | Watts = volts times amps |
| Current (I) | **I = P ÷ E** | **Amps = watts divided by volts** |
| Voltage (E) | E = P ÷ I | Volts = watts divided by amps |

The same circle memory aid works: **P** on top, **E** and **I** on the bottom.

## The Amperage Calculation You Will Use Most: Amps = Watts ÷ Volts

This is the calculation you will do more than any other. When you know a fixture's watts and the
circuit voltage, you can find the current it draws.

### Example 1: The Simplest Case
A 120 W load on a 120 V circuit:

> I = P ÷ E = 120 W ÷ 120 V = **1 A**

Memorize this one. It is your reference point: at 120 V, every 120 W is 1 amp.

### Example 2: Common 120 V Loads

| Load | Calculation | Current |
|---|---|---|
| 60 W fixture | 60 ÷ 120 | 0.5 A |
| 100 W lamp | 100 ÷ 120 | 0.83 A |
| 240 W of lighting | 240 ÷ 120 | 2 A |
| 1,200 W of lighting | 1,200 ÷ 120 | 10 A |
| 1,800 W work light | 1,800 ÷ 120 | 15 A |

### Example 3: 277 V Loads
Commercial buildings often run lighting at 277 V.

| Load | Calculation | Current |
|---|---|---|
| 277 W of lighting | 277 ÷ 277 | **1 A** |
| 40 W LED troffer | 40 ÷ 277 | 0.14 A |
| 150 W LED wall pack | 150 ÷ 277 | 0.54 A |
| 554 W of lighting | 554 ÷ 277 | 2 A |
| 2,770 W of lighting | 2,770 ÷ 277 | 10 A |

Notice the pattern: at 277 V, every 277 W is 1 amp.

### Example 4: 208 V and 480 V Loads
Some fixtures connect hot-to-hot between two phases (Lesson 10).

| Load | Calculation | Current |
|---|---|---|
| 200 W fixture at 208 V | 200 ÷ 208 | 0.96 A |
| 1,080 W input (1,000 W metal halide lamp plus ballast) at 480 V | 1,080 ÷ 480 | 2.25 A |

## Why the Same Fixture Draws Less Current at 277 V

Take one LED troffer with a universal (120-277 V) driver. Its label says **40 W input**.

| Supply | Calculation | Current |
|---|---|---|
| 120 V | 40 ÷ 120 | **0.33 A** |
| 277 V | 40 ÷ 277 | **0.14 A** |

The fixture makes the same light and uses the same 40 W either way, because the driver regulates its
output to the LEDs. To deliver the same power from a higher voltage, it needs less current. Since
P = E × I, if E goes up about 2.3 times (120 to 277), I goes down about 2.3 times.

This is the main reason commercial buildings use 277 V for lighting:

- **Less current** for the same light.
- **More fixtures** per circuit.
- **Less voltage drop** and smaller wire for the same load (Lesson 14).

### Careful: This Applies to Drivers and Ballasts, Not to Plain Resistors

"Higher voltage, less current" is true for equipment designed to deliver a **fixed power** across a
voltage range, such as universal LED drivers and universal electronic ballasts.

It is **not** true for a fixed resistance like an incandescent filament. A 100 W, 120 V lamp has a hot
resistance of 144 Ω. Put it on 277 V and, by Ohm's law, I = 277 ÷ 144 ≈ 1.9 A, more than double its
normal 0.83 A. Its power would try to jump to about 277 × 1.9 ≈ 530 W. The filament fails almost
instantly, and the bulb can rupture.

The same thing happens to a **120 V-only** driver or ballast put on 277 V: its parts are not built for
the higher voltage and it fails, sometimes with smoke or a pop. That is why you **must match equipment
to the measured voltage** (Lesson 10).

## The Other Power Formulas

Combining Ohm's law with Watt's law gives two more useful forms:

| Formula | Use it when you know | Why it matters |
|---|---|---|
| P = I² × R (I × I × R) | Current and resistance | Heat at a bad connection or in a wire rises with the **square** of the current |
| P = E² ÷ R (E × E ÷ R) | Voltage and resistance | Power of a resistive load at a given voltage |

**Example:** the incandescent lamp above. P = E² ÷ R = 120 × 120 ÷ 144 = 14,400 ÷ 144 = **100 W**. It
checks out.

## Input Watts vs. Lamp Watts

A fixture's **lamp watts** and its **input watts** are not always the same.

- A **four-lamp T8 fluorescent troffer** with 32 W lamps has 128 W of lamps, but with a typical
  electronic ballast it draws about 110 W from the circuit (ballasts often drive lamps slightly below
  their full rating). The exact number is on the ballast label.
- A **400 W metal halide** fixture draws about 455 to 460 W from the circuit, because the magnetic
  ballast has its own losses.
- An **LED fixture's** label usually lists **input watts**, which already include the driver.

For circuit calculations, always use **input watts** or **input amps** from the label, not lamp watts.

> **Note:** For AC equipment with ballasts and drivers, watts ÷ volts gives a close estimate of current,
> but the real current is a little higher because of **power factor** (covered in the Electrical
> Fundamentals II course). Good LED drivers have a power factor of 0.9 or more, so the estimate is close.
> When the label lists **input current**, use it.

## How Many Fixtures Can Go on a Circuit?

Lighting is usually a **continuous load** (on for 3 hours or more). In most cases the NEC limits a
continuous load on a branch circuit to **80% of the breaker rating** (equivalently, the circuit is sized
at 125% of the continuous load).

### Step 1: Find the usable current
20 A breaker × 0.80 = **16 A** usable for continuous lighting.

### Step 2: Find the current per fixture
A 60 W fixture: at 120 V, 60 ÷ 120 = 0.50 A. At 277 V, 60 ÷ 277 ≈ 0.217 A.

### Step 3: Divide
- At 120 V: 16 ÷ 0.50 = **32 fixtures**.
- At 277 V: 16 ÷ 0.217 ≈ 73.8, so **73 fixtures**.

Always **round down** when counting fixtures. 73.8 fixtures means 73 fit; the 74th would put the
circuit over the limit.

### Another Way: Circuit Capacity in Watts

| Circuit | Full capacity (A × V) | 80% for continuous lighting |
|---|---|---|
| 20 A at 120 V | 2,400 W | 1,920 W |
| 20 A at 277 V | 5,540 W | 4,432 W |
| 15 A at 120 V | 1,800 W | 1,440 W |

1,920 W ÷ 60 W = 32 fixtures at 120 V, and 4,432 W ÷ 60 W ≈ 73.9, so 73 fixtures at 277 V: the same
answers.

Designers also consider voltage drop, driver inrush current (Lesson 12) and how the lights are
switched, so real circuits often carry fewer fixtures than the maximum.

> **Our rule:** You do not design circuits at this level. **Never add fixtures to an existing circuit,
> or move fixtures between circuits, without approval.** Each fixture added in parallel adds current,
> and an overloaded circuit overheats wiring and trips breakers. If a customer asks for extra fixtures,
> note it and pass it to your supervisor.

## Practice Problems

1. A 240 W load on 120 V. Find the current.
2. A 100 W LED fixture on 277 V. Find the current.
3. A clamp reading shows 3 A on a 120 V lighting circuit. About how many watts is it supplying?
4. How many 40 W troffers (input watts) can go on a 20 A, 277 V circuit using the 80% rule?
5. A 120 V-only incandescent lamp has a hot resistance of 240 Ω. What current would it draw on 277 V,
   and what will happen?

**Answers:** (1) 240 ÷ 120 = 2 A. (2) 100 ÷ 277 ≈ 0.36 A. (3) 120 × 3 = 360 W (a close estimate).
(4) 4,432 W ÷ 40 W ≈ 110.8, so 110 troffers (in practice, far fewer for voltage
drop and control reasons). (5) 277 ÷ 240 ≈ 1.15 A, more than double the 0.5 A it draws at 120 V; the
filament burns out almost immediately.

> **Think ahead:** You are sent to replace a failed driver. The work order says "120 V," but the
> building is a large warehouse. Before you leave the shop, what drivers will you bring, and why? (A
> universal 120-277 V driver covers both cases. You still have the circuit voltage measured with a meter
> before installing anything.)

## Key Takeaways
- Watt's law: P = E × I. Amps = watts ÷ volts: 120 W ÷ 120 V = 1 A, and 277 W ÷ 277 V = 1 A.
- The same driver-based fixture draws less current at 277 V than at 120 V because it delivers the same watts with more voltage.
- A fixed resistance such as a 120 V incandescent lamp draws more current at higher voltage and fails; always match equipment to the measured voltage.
- Use input watts or input amps from the label, not lamp watts, for circuit calculations.
- Continuous lighting is limited to 80% of the breaker rating: 16 A on a 20 A circuit (1,920 W at 120 V, about 4,430 W at 277 V).
- Never add fixtures to a circuit without approval.
