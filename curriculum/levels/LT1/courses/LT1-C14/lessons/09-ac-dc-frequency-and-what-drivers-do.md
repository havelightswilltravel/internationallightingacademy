---
title: "AC vs DC, Frequency, and What Drivers and Ballasts Do"
minutes: 60
video:
video_suggestion: >
  A trainer shows a battery-powered lamp (DC) beside a plug-in lamp (AC), then an oscilloscope or
  animation of the 60 Hz sine wave with the peak and RMS values marked. He opens a failed LED driver
  case (a scrap unit, de-energized and discharged) and points to the input section, the large
  capacitors, the switching section and the output leads, explaining each block in one sentence.
  Close with a fluorescent ballast and an HID ballast and capacitor side by side, and a warning
  that capacitors can hold a charge.
---

## Direct Current (DC)

**Direct current** flows in one direction only, with a steady polarity: a positive (+) side and a
negative (−) side.

Where you find DC in lighting work:

- **Batteries** in emergency packs, exit signs and cordless tools.
- **The output of LED drivers.** LEDs run on DC, so the driver converts AC to DC.
- **Low-voltage control signals**, such as 0-10 V dimming (covered in the Dimming Systems course).
- **Solar panels** and some low-voltage and power-over-Ethernet lighting systems.

Polarity matters on DC. LEDs only light when connected the right way around (+ to +). Reversing a
battery or an LED connection may do nothing, or may damage the part.

## Alternating Current (AC)

**Alternating current** reverses direction many times per second. The voltage rises from zero to a
positive peak, falls back through zero to a negative peak, and returns to zero. That smooth, repeating
shape is called a **sine wave**, and one complete trip is one **cycle**.

- **Frequency** is the number of cycles per second, measured in **hertz (Hz)**.
- In North America, the utility supplies AC at **60 Hz**: 60 complete cycles every second. Much of the
  rest of the world uses **50 Hz**.
- Because the voltage passes through zero twice in each cycle, there are **120 zero crossings per
  second** at 60 Hz.

### Why We Use AC

AC is used for power distribution because **transformers** can easily raise and lower AC voltage.
Utilities send power long distances at very high voltage (which needs less current and so loses less
energy in the wires), then transformers step it down to 480, 277, 208 and 120 V for buildings.
Transformers do not work on steady DC.

### RMS and Peak Voltage

When we say "120 volts AC," we mean the **effective (RMS)** value, the value that produces the same
heating as 120 V DC. The actual voltage swings higher than that at each peak:

| Nominal (RMS) | Approximate peak (RMS × 1.414) |
|---|---|
| 120 V | 170 V |
| 208 V | 294 V |
| 277 V | 392 V |
| 480 V | 679 V |

Your meter displays RMS. A **true-RMS** meter reads correctly on the distorted waveforms that electronic
drivers create; the Tools & Basic Meter Use course covers meter selection, and the Electrical
Fundamentals II course goes deeper into waveforms.

| | AC | DC |
|---|---|---|
| Direction | Reverses (60 times a second in North America) | One direction |
| Typical sources | Utility, generators, transformers | Batteries, drivers, solar |
| Lighting uses | Branch circuits feeding fixtures | LED arrays, emergency batteries, control signals |
| Meter setting | V~ (AC volts) | V⎓ (DC volts) |

> **Tip:** Set the meter to the right type before you take any reading. A DC setting on an AC circuit (or
> the reverse) can read zero or nonsense, and a misleading "0 V" is exactly the reading that gets people
> hurt.

## Flicker and Stroboscopic Effect

Light from a lamp on 60 Hz AC brightens and dims as the voltage rises and falls, twice per cycle:
**120 times a second**. Old magnetic fluorescent and HID ballasts let this flicker through. Most people
do not notice it directly, but it can cause headaches for some, and near **rotating machinery** it can
make a spinning shaft or saw blade look slowed or stopped (the stroboscopic effect), a real hazard in
shops and plants. Good electronic ballasts and LED drivers reduce flicker greatly; cheap ones may not.

## What an LED Driver Does

LEDs need **low-voltage DC** at a **controlled current**. The building supplies **high-voltage AC**. The
driver bridges the gap. At a high level, a typical driver:

| Block | What it does |
|---|---|
| **Input and filter** | Accepts 120-277 V AC (or whatever its label says) and blocks electrical noise |
| **Rectifier** | Turns AC into pulsing DC |
| **Power factor correction** | Draws current smoothly from the line so the driver uses the circuit efficiently |
| **Capacitors** | Smooth the DC and store energy |
| **Switching converter** | Converts to the output voltage and current the LEDs need |
| **Output regulation** | Holds the output at a constant current (for example, 700 mA) or constant voltage (for example, 24 V DC for tape light) |
| **Dimming input** (if present) | Responds to a control signal such as 0-10 V |

Two kinds of driver output:

- **Constant current** drivers (most fixtures and LED boards) hold the current steady, for example
  **350, 500, 700 or 1,050 mA**, and let the voltage float within a range (for example, 25-42 V DC).
- **Constant voltage** drivers (tape light, sign modules) hold a steady voltage, usually **12 or 24 V
  DC**, and the LED products connected in parallel each draw their own current.

A replacement must match the output type, the output current or voltage, and the wattage range. Lesson
15 shows how to read a driver label.

## What a Ballast Does

Fluorescent and HID lamps are **gas discharge** lamps. Once lit, the gas conducts more and more easily,
so without something to limit it, the current would climb until the lamp destroyed itself. The
**ballast**:

1. Provides a **high starting voltage** to strike the arc.
2. **Limits the current** once the lamp is running.
3. For some types, **heats the lamp cathodes** before or during starting.

- **Magnetic ballasts** use a heavy coil (and, for HID, often a capacitor and an igniter) and run the
  lamp at 60 Hz.
- **Electronic ballasts** convert the power to a high frequency (typically above 20,000 Hz), which
  improves efficiency and nearly eliminates visible flicker and hum.

## Transformers in Lighting

A **transformer** changes AC voltage up or down using two coils. You will see them in low-voltage
landscape lighting (120 V down to 12 V), neon and sign transformers (stepping **up** to thousands of
volts), and building distribution (480 V down to 208/120 V). Remember: lower voltage on the secondary
means **higher** current on that side for the same power.

## Capacitors Store Energy

Drivers, electronic ballasts and HID ballasts contain **capacitors**, which store electrical charge.
A capacitor can stay charged for a while **after power is turned off**.

> **Safety:** Treat capacitors as live until discharged. Large HID ballast capacitors and driver
> capacitors can give a shock even with the circuit locked out. Keep your fingers off capacitor
> terminals, and follow the discharge procedure you are trained on.

> **Our rule:** A replacement capacitor must match the **µF (microfarad) rating** of the original. Its
> **voltage rating may be equal or higher**, never lower.

## Emergency Equipment Has Its Own Source

Emergency ballasts, emergency drivers, exit signs and battery packs contain **batteries** that can
power the lamps (or their own circuits) when normal power is off. Turning off and locking out the
branch circuit does **not** make these fixtures dead. Disconnect the battery as the manufacturer
instructs and verify absence of voltage before working on them.

> **Safety check:** You are about to replace a driver in a fixture that also has an emergency driver.
> Name every energy source in the fixture (the branch circuit, any unswitched emergency feed, the
> battery, stored charge in capacitors). For each, what control eliminates it before you put your hands
> inside?

## Key Takeaways
- DC flows one way with fixed polarity; AC reverses direction, 60 times a second (60 Hz) in North America.
- AC is used for distribution because transformers can raise and lower its voltage.
- Meters read RMS; the peak of a 120 V circuit is about 170 V and of a 277 V circuit about 392 V.
- An LED driver converts line-voltage AC to regulated DC (constant current or constant voltage) for the LEDs.
- A ballast starts a gas-discharge lamp and limits its current; electronic ballasts run at high frequency.
- Capacitors and batteries can hold energy after the circuit is off; a replacement capacitor matches µF with an equal or higher voltage rating.
