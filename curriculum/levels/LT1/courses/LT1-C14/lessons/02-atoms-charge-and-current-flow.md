---
title: "Atoms, Charge and Current Flow"
minutes: 50
video:
video_suggestion: >
  A trainer uses a simple animation of a copper atom (nucleus with one loose outer electron) and
  then a clear plastic tube packed end to end with marbles: pushing one marble in at one end makes
  a marble pop out the other end instantly, even though each marble moved only a little. Then a
  battery, switch and lamp on a training board: close the switch and the lamp lights instantly.
  Finish with a clamp meter around one conductor of a working extension-cord load box showing that
  current makes a magnetic field the meter can sense.
---

## Why Start With Atoms?

You will never see an electron. But a simple picture of what is happening inside a wire answers a lot
of questions you will have in the field: why copper carries current and plastic does not, why the light
comes on instantly, why a circuit has to be a complete loop, and why the "used" electricity does not
pile up in the fixture. This lesson gives you that picture in plain terms.

## Everything Is Made of Atoms

All matter is made of **atoms**. Each atom has:

| Part | Where it is | Charge |
|---|---|---|
| **Protons** | In the center (nucleus) | Positive (+) |
| **Neutrons** | In the nucleus | No charge |
| **Electrons** | Moving around the nucleus | Negative (−) |

A normal atom has the same number of protons and electrons, so the charges balance and the atom is
neutral. Opposite charges attract (+ and −), and like charges repel (− and −, or + and +). That push
and pull between charges is the force behind everything electrical.

## Conductors Have Loose Electrons

In most materials, electrons are held tightly by their atoms. In metals, the outermost electrons are
held so loosely that they drift freely from atom to atom. These are called **free electrons**.

- A **copper** atom has 29 electrons, but only one in its outer shell, and that one is loosely held.
  A piece of copper wire contains an enormous number of these free electrons. That is what makes copper
  an excellent **conductor**.
- **Aluminum**, **silver**, **gold** and **steel** are also conductors. Silver is slightly better than
  copper but far too expensive for wire; aluminum is lighter and cheaper but conducts less well, so an
  aluminum wire must be larger to carry the same current.
- In **insulators** such as plastic, rubber, glass, porcelain and dry wood, electrons are tightly held.
  Very little current can flow, which is why these materials cover and support conductors.

The wire is already full of free electrons before you turn anything on. A battery or the utility does
not supply the electrons. It supplies the **push** that moves the electrons already in the wire.

## What "Charge" and "Current" Mean

**Charge** is the property that makes electrons and protons push and pull on each other. Charge is
counted in **coulombs**. One coulomb is the charge of about 6.24 billion billion electrons
(6,240,000,000,000,000,000).

**Current** is how much charge moves past a point each second:

> **1 ampere (amp) = 1 coulomb of charge passing a point per second**

So a fixture drawing 1 amp has roughly six billion billion electrons' worth of charge moving through its
wires every second. You do not need that number on the job; you need the idea: **current is a rate of
flow**, like gallons per minute in a pipe.

## The Marble Tube: Why the Light Comes On Instantly

If the electrons in a wire actually move very slowly (in a typical lighting wire they drift along at a
fraction of a millimeter per second), why does the light come on the instant you flip the switch?

Picture a tube completely full of marbles. Push one marble in at one end and a marble pops out the other
end **right away**, even though each marble moved only a tiny distance. The push travels through the
whole line almost instantly.

A wire works the same way. It is already full of free electrons. When voltage is applied, the push
travels down the wire at a large fraction of the speed of light, and electrons all along the circuit
start moving at once. The lamp lights immediately, even though no single electron traveled from the
panel to the lamp.

With **alternating current** (AC, Lesson 9), the electrons do not travel down the wire at all. They
move back and forth in place, 60 times a second. Energy is still delivered, the same way a saw blade
moving back and forth still cuts.

## A Circuit Must Be a Complete Loop

Electrons are pushed away from one side of the source and pulled toward the other side. For current to
keep flowing, there has to be a **complete loop** from the source, through the load and back to the
source. This loop is a **circuit**.

- Break the loop anywhere (open switch, broken wire, burned-out filament, loose neutral) and current
  stops everywhere in that loop.
- The electrons are **not used up** in the fixture. The same amount of current that goes out on the
  hot wire comes back on the neutral. What the fixture uses is **energy**, which it turns into light
  and heat.

This is a key troubleshooting idea: in a simple circuit, the current in the hot and the neutral is the
same. (A GFCI uses exactly this fact, as you will see in Lesson 12. If some current leaks out through a
person to ground, the hot and neutral no longer match, and the GFCI trips.)

## Energy Is What Gets Delivered

The source does work pushing charge around the loop. As charge flows through the load, that energy is
converted into something useful (and some waste):

| Load | Energy becomes |
|---|---|
| Incandescent lamp | Mostly heat, a little light |
| LED | Light, plus heat at the LED chips and in the driver |
| Fluorescent or HID lamp | Light, plus heat in the lamp and ballast |
| Motor (fan, lift) | Motion, plus heat |
| A loose connection | Heat, in exactly the wrong place |

Heat appears wherever current flows through resistance, which is why loose and corroded connections
get hot. You will calculate that heat in Lesson 5.

## Two Ways to Describe Direction

Early scientists guessed that current flowed from **positive to negative**. Later they discovered the
moving particles in a wire are electrons, which are negative and actually move from **negative to
positive**.

- **Conventional current**: + to −. Used on most diagrams, in engineering and on product labels.
- **Electron flow**: − to +. What the electrons physically do.

Both describe the same circuit and give the same answers in every calculation. Do not let a book or a
co-worker who uses the other one confuse you. For AC, the direction reverses 60 times a second anyway.

## Current Makes Magnetism

Whenever current flows, it creates a **magnetic field** around the conductor. This is not just
theory; it is how much of your equipment works:

- A **clamp meter** measures current by sensing the magnetic field around one conductor, without
  touching it.
- **Magnetic ballasts, transformers, relays and contactors** use coils of wire to create strong magnetic
  fields.
- If you clamp a meter around **both** the hot and the neutral of the same circuit, the fields cancel
  (equal current flowing in opposite directions) and the meter reads about zero. You must clamp around
  **one** conductor.

> **Qualified persons only:** Check for live voltage only after your supervisor has deemed you qualified for this task, wearing the required PPE and using a CAT-rated meter verified live-dead-live.

The notice above applies to clamp-meter current readings too: any meter reading taken on an energized
circuit is for qualified persons. At this level, you watch and record.

## Static Electricity

Static electricity is charge that builds up on a surface instead of flowing in a circuit, for example
when you walk across carpet and then touch a metal door handle. The spark is the charge suddenly
flowing to balance out.

Static matters in lighting because **electrostatic discharge (ESD)** can damage LED chips and the
electronics in drivers and sensors. Handle LED boards by their edges, do not touch the LED chips, and
keep replacement boards and drivers in their packaging until you install them.

> **Think ahead:** You are about to replace an LED board in a downlight. Before you open the box,
> think through the steps: lockout and verify, where you will set the new board so it is not scratched
> or zapped, how you will hold it, and where the old one goes. What would you do differently if the
> work area is carpeted and the air is very dry?

## Key Takeaways
- Atoms have positive protons, neutral neutrons and negative electrons; opposite charges attract.
- Metals such as copper have loose free electrons, which makes them conductors; insulators hold their electrons tightly.
- Current is the rate of charge flow: 1 amp is 1 coulomb per second.
- The push travels almost instantly even though electrons drift slowly; with AC they move back and forth in place.
- Current needs a complete loop; the same current that leaves on the hot returns on the neutral, and the load uses energy, not electrons.
- Current creates a magnetic field, which is how clamp meters, ballasts, transformers and contactors work.
