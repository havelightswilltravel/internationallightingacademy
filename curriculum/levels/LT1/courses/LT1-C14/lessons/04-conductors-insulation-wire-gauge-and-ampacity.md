---
title: "Conductors, Insulation, Wire Gauge & Ampacity"
minutes: 60
video:
video_suggestion: >
  At a shop workbench, a trainer lays out short pieces of 18, 14, 12, 10 and 8 AWG copper wire and a
  piece of aluminum conductor, and holds each up next to a wire gauge. He reads the printing on a
  piece of THHN/THWN-2 aloud, strips a conductor correctly and then shows a nicked one. He points to a
  fixture whip and a fixture label that says "use wire rated for at least 90°C." Close-up of a
  melted splice from a fixture that was overloaded, with the trainer explaining what happened.
---

## Why Wire Matters to a Lighting Technician

You will not size building wiring at this level. That is design and electrician work. But you will
handle wire every day: fixture whips, ballast and driver leads, splices, pole-base connections and
extension cords. You need to recognize the wire in front of you, know whether it is right for the job,
and spot wire that is overloaded, damaged or the wrong kind.

## Conductor Materials

| Material | Where you see it | Notes |
|---|---|---|
| **Copper** | Almost all branch circuits, fixture wire, cords | Excellent conductor, strong, easy to terminate |
| **Aluminum** | Larger feeders, some older branch circuits, some pole runs | Conducts about 60% as well as copper, so it must be larger for the same current. Needs connectors and terminals marked for aluminum (AL, AL/CU or CO/ALR) |
| **Copper-clad aluminum** | Occasionally | Treated like aluminum for terminations in many cases; check the device marking |

> **Safety:** Never splice aluminum to copper with an ordinary twist-on connector unless the connector
> is listed for that combination. Aluminum expands, contracts and oxidizes differently from copper,
> and the wrong connection loosens, heats and can start a fire. If you find aluminum branch wiring,
> stop and ask your supervisor how our company handles it.

### Solid and Stranded

- **Solid** wire is one conductor. It is common in building wiring (14 to 10 AWG).
- **Stranded** wire is many fine strands twisted together. It is more flexible, so it is used in
  fixture whips, ballast and driver leads, cords and larger sizes.
- When you strip stranded wire, **do not cut strands**. Every missing strand reduces the copper
  available to carry current and creates a hot spot.

## Wire Gauge (AWG)

In the United States, wire size is given in **American Wire Gauge (AWG)**. The system runs backward
from what you might expect:

> **The smaller the AWG number, the larger the wire.**

| Size | Typical lighting use |
|---|---|
| 18 AWG | Fixture wire and leads inside fixtures; ballast and driver leads; low-voltage control wire |
| 16 AWG | Some fixture whips and cords |
| 14 AWG | 15 A branch circuits |
| 12 AWG | 20 A branch circuits (the most common commercial lighting circuit) |
| 10 AWG | 30 A circuits, or 20 A circuits on long runs to reduce voltage drop |
| 8 AWG and larger | Long parking-lot and site-lighting runs, feeders |

Useful rules of thumb:
- Every **3 gauge sizes** smaller in number, the copper area roughly **doubles** (and resistance
  roughly halves). Going up one standard size, from 14 AWG to 12 AWG or from 12 AWG to 10 AWG, adds about
  60% more copper each time.
- Sizes larger than 1 AWG continue as 1/0, 2/0, 3/0, 4/0 ("one aught," "two aught"), then in thousands
  of circular mils (kcmil). You will see those on feeders, not on lighting branch circuits.

### Resistance of Common Copper Wire

| Copper size | Approximate resistance per 1,000 feet |
|---|---|
| 14 AWG | 3.1 Ω |
| 12 AWG | 1.9 Ω |
| 10 AWG | 1.2 Ω |
| 8 AWG | 0.76 Ω |

These are approximate values for uncoated copper at normal operating temperature (from the NEC
Chapter 9 conductor properties table). They are small numbers, but on a long run they add up. You will
use them for voltage drop in Lesson 14.

## Insulation

Insulation keeps current in the conductor and keeps you out of the circuit. The letters printed on the
wire tell you what the insulation is rated for.

| Marking | What it tells you |
|---|---|
| **THHN** | **T**hermoplastic, **H**igh **H**eat (90°C), **N**ylon jacket; for dry and damp locations |
| **THWN / THWN-2** | Thermoplastic, heat resistant, rated for **W**et locations; "-2" means 90°C wet or dry |
| **XHHW** | Cross-linked insulation, high heat, wet-rated; common in some feeders and pole runs |
| **600 V** | The maximum voltage the insulation is rated for. Building wire is typically 600 V |
| **90°C** | The maximum conductor temperature the insulation can handle continuously |

Most building wire you see is dual-marked **THHN/THWN-2**, which covers dry, damp and wet locations.

### Fixture Labels and Wire Temperature

Some fixtures, especially recessed fixtures and some HID fixtures, get hot where the supply wires
connect. Their labels may say something like **"Use supply wires rated for at least 90°C."** Older
wiring rated for 60°C can bake and crack in those fixtures. If the label calls for a higher-temperature
wire than what is in the ceiling, report it rather than connecting and leaving.

### Signs of Damaged Insulation

- Cracked, brittle or crumbling insulation (often from heat in old fixtures).
- Discolored or melted insulation near terminals or splices.
- Nicks and cuts from sharp fixture edges, missing bushings or careless stripping.
- Insulation pushed back from a splice, leaving bare copper outside the connector.

> **Safety:** Damaged insulation is a shock and fire hazard. Never tape over a damaged conductor and
> move on. Report it, and repair it only if it is within your training and scope.

### Cords Are Not Building Wire

Extension cords and flexible cords are temporary. Inspect them before each use. A cord with damaged
insulation, exposed conductors, a missing ground pin or a damaged plug is removed from service: at our
company, both ends are cut off and the wire is recycled. Cords are never repaired. (All other failed
equipment, such as tools and chargers, is red-tagged and removed from service.)

## Ampacity: How Much Current a Wire Can Carry

**Ampacity** is the maximum current a conductor can carry continuously without exceeding its
temperature rating. Current makes heat (Lesson 5 shows why). Too much current overheats the wire,
damages the insulation and can start a fire.

Ampacity depends on several things:

| Factor | Effect on how much current the wire can safely carry |
|---|---|
| Wire size | Larger wire carries more |
| Material | Copper carries more than aluminum of the same size |
| Insulation temperature rating | Higher-rated insulation can carry more, **but** terminations and devices often limit you to 60°C or 75°C values |
| Surrounding temperature | Hot attics, rooftops and inside hot fixtures reduce it |
| Bundling | Many current-carrying wires in one conduit or bundle reduce it, because they cannot shed heat |

The full ampacity tables are in the NEC and are used by designers and electricians. At this level,
remember these common copper limits for **overcurrent protection** of small conductors:

| Copper size | Common maximum breaker size |
|---|---|
| 14 AWG | 15 A |
| 12 AWG | 20 A |
| 10 AWG | 30 A |

That is why a 20 A lighting circuit has 12 AWG copper (or larger), and why **you never put a larger
breaker on a circuit** to stop it tripping. The breaker size is chosen to protect the wire. A 30 A
breaker on 12 AWG wire would let the wire overheat before the breaker ever tripped.

**Fixture wire** inside fixtures is small (often 18 AWG) because it carries only one fixture's current,
usually well under 1 A. It is protected because the fixture's total current is small, not because it
could carry a branch circuit's worth.

> **Example figures only:** Wire sizes and breaker sizes in this lesson are common, simplified examples
> to build understanding. Actual sizing is done by designers and electricians using the NEC and local
> amendments, and many factors can change the answer.

## Wire Color Is a Clue, Not Proof

Colors tell you what a wire is **supposed** to be:

| Color | Intended use |
|---|---|
| Black, red, blue (120/208 V) and brown, orange, yellow (277/480 V) | Hot (ungrounded) conductors, by common convention |
| White or gray | Neutral (grounded conductor) |
| Green, green with yellow stripe, or bare | Equipment ground |

The hot-conductor color schemes are common practice, not a guarantee. Wires get re-marked, installers
make mistakes, and a white wire is sometimes used as a hot in switch loops (it should be re-marked with
tape, but often is not). Lesson 11 covers each wire's job in detail.

> **Our rule:** Wire colors, like panel schedules and labels, never tell you the voltage. Always
> measure with a meter.

> **Safety check:** You are asked to replace a fixture whip that looks heat-damaged. Before the job:
> name the hazards (shock, fire from the damaged insulation, the ladder), then choose controls in
> hierarchy order. What eliminates the shock hazard? What wire and connectors do you need to bring,
> and how will you confirm the replacement wire's temperature rating matches the fixture label?

## Key Takeaways
- Copper is the standard conductor; aluminum must be larger and needs connectors marked for it.
- Smaller AWG number means larger wire; 14 AWG goes with 15 A, 12 AWG with 20 A and 10 AWG with 30 A in common copper circuits.
- Insulation markings such as THHN/THWN-2, 600 V and 90°C tell you where and how hot the wire can be used; follow fixture labels that call for 90°C supply wire.
- Ampacity is limited by heat: wire size, material, temperature, bundling and terminations all matter.
- Breakers are sized to protect the wire; never install a larger breaker to stop tripping.
- Wire color is a clue, not proof; always measure voltage with a meter.
