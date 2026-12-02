---
title: "Opens, Shorts, Ground Faults, Breakers and Fuses"
minutes: 60
video:
video_suggestion: >
  On a guarded training board fed through a 15 A breaker, a trainer demonstrates in sequence: an
  open (a disconnected splice, lamp goes out, breaker stays on), an overload (several heaters added
  until the breaker trips after a delay), and a ground fault on a GFCI-protected cord (a test resistor
  from hot to ground trips the GFCI instantly). Then show cutaway views of a thermal-magnetic breaker
  and a time-delay fuse, and an in-line fuse holder from a pole base. Close with the trainer saying:
  "one reset, then stop and report."
---

## What Can Go Wrong in a Circuit

Almost every electrical problem you will find is one of a few types. Learn them by name; the name tells
you what is happening to the current.

| Fault | What happens | Current | What you see |
|---|---|---|---|
| **Open** | The path is broken | Zero | Fixture or group dark; breaker stays on |
| **Short circuit** | Hot touches neutral (or another hot) with almost no resistance between | Extremely high | Breaker trips instantly; scorch marks, a bang or flash |
| **Ground fault** | Hot touches ground, a grounded metal part, or a person | High (or small through a person) | Breaker or GFCI trips; metal parts may be energized; shock hazard |
| **Overload** | Too much load on a circuit that is otherwise wired correctly | Above the breaker rating | Breaker trips after a delay, often after the lights have been on a while |
| **High-resistance connection** | Loose or corroded splice adds resistance | Normal or lower | Heat, discoloration, flicker, dim lamps, intermittent operation |

## Why Shorts Make Such High Current

Ohm's law explains it. A normal fixture might have an effective resistance of hundreds of ohms. A short
from hot to neutral through a few feet of wire might be only **0.1 Ω**.

- I = E ÷ R = 120 ÷ 0.1 = **1,200 A** (in practice limited by the wiring and transformer, but still
  hundreds or thousands of amps).

That current can melt copper, throw molten metal and start fires in a fraction of a second. The breaker's
job is to open the circuit before that happens.

## Overloads Happen Slowly

An overload is current somewhat above what the circuit is built for, for example 24 A on a 20 A
circuit. The wiring heats gradually. A breaker gives overloads time, because short overloads (like the
moment equipment starts) are normal. A sustained overload trips the breaker after seconds or minutes.

Overloads on lighting circuits usually come from someone adding fixtures or plugging extra equipment
into a lighting circuit. That is why you never add fixtures without approval.

## What a Circuit Breaker Does

A breaker is an automatic switch in series with the hot conductor. A standard thermal-magnetic breaker
has two trip mechanisms:

| Mechanism | Responds to | Speed |
|---|---|---|
| **Thermal** (a bimetal strip that bends when heated) | Overloads | Slow: the larger the overload, the faster it trips |
| **Magnetic** (an electromagnet) | Short circuits and large ground faults | Instant |

Important points:
- A breaker is sized to **protect the wire** from overheating (Lesson 4). It does **not** protect people
  from shock. A current that can kill you (well under 1 A) will never trip a 20 A breaker.
- A breaker can be reset after it trips. A fuse cannot.
- A breaker that trips again right after reset means the short, ground fault or overload is still there.
- Breakers wear out. A breaker that is hot to the touch, buzzing, discolored or trips at low current may
  be failing; report it.

> **Our rule:** If you are authorized to reset a breaker, reset it **once**. If it trips again, do not
> keep resetting it: stop, find out why, and report it. Repeated resets can turn a fault into a fire or
> an arc flash.

> **Company stance; your company decides its own.** At our company, a technician working under the
> supervision of an electrician may remove a panel's dead front and replace a breaker. Other companies
> may set a stricter rule, and local licensing may require more; follow your company's written policy.
> Opening a panel is energized-work exposure: the qualified-person rule, PPE and approach boundaries
> still apply. Never on your own, and never main breakers, switchgear, switchboards or medium voltage.

## What a Fuse Does

A **fuse** contains a metal link that melts when too much current flows, opening the circuit
permanently. Fuses are common in:
- **Pole bases and handholes** of parking-lot lights (in-line fuse holders on each fixture feed).
- **Some fixtures and ballasts** (internal or in-line fuses).
- **Older buildings** and equipment disconnects.

| Fuse type | Behavior | Typical use |
|---|---|---|
| **Fast-acting** | Blows quickly on any overcurrent | Electronics, some fixture fuses |
| **Time-delay** (dual-element) | Rides through brief inrush, blows on sustained overload or short | Motors, transformers, HID ballasts with high starting current |

> **Safety:** Replace a fuse **only with the same type, voltage rating and amp rating.** Never install a
> larger fuse, wrap a fuse in foil, or bypass a fuse holder. A blown fuse is a symptom. Find out why it
> blew before you replace it, and check whether the new one holds.

## Protecting People: GFCIs

A **ground-fault circuit interrupter (GFCI)** compares the current going out on the hot with the current
coming back on the neutral. Normally they are equal. If some current is leaking to ground, possibly
through a person, the two do not match, and the GFCI trips when the difference reaches about **5 mA**
(it is designed to trip between 4 and 6 mA), within a fraction of a second.

- GFCIs are what protect **people** from shock. Breakers protect wire.
- You will see GFCIs as receptacles, breakers and portable cord-end units.
- Use GFCI protection for corded tools and extension cords on job sites, as required by OSHA and your
  company's program.
- A GFCI that trips often on a lighting circuit may be telling you about a real problem, such as
  moisture in an outdoor fixture or a damaged cord, not just being "touchy."

## Arc-Fault Protection (AFCI)

An **arc-fault circuit interrupter (AFCI)** watches for the electrical signature of arcing, such as a
damaged cord or loose connection that sparks. AFCIs are required mainly in dwelling units, so you will
see them more in residential and multifamily work than in commercial lighting.

## Inrush and Nuisance Tripping

LED drivers and electronic ballasts charge their internal capacitors the instant power is applied. For
a fraction of a millisecond, each one can draw a current spike many times its running current. One
driver's spike is harmless. Fifty drivers switched on together can trip a breaker or weld the contacts
of a relay or contactor, even though the running current is well within limits. If a circuit trips only
at the moment the lights switch on, mention inrush in your report. Designers solve it with breaker
selection, inrush limiters or by splitting loads.

## Matching Symptoms to Causes

| Symptom | Most likely cause |
|---|---|
| Breaker trips instantly when switched on | Short circuit or ground fault |
| Breaker trips after the lights have been on a while | Overload (too much load) or a failing breaker |
| Breaker trips only at switch-on, then holds after reset | Inrush from many drivers, or a marginal fault |
| GFCI trips in wet weather | Moisture in an outdoor fixture, box or cord |
| Fixture dark, breaker on, no trips | Open: lamp, driver, switch, splice or neutral |
| Pole light dark, others on the circuit lit | Blown in-line fuse in that pole's base, or a fault in that fixture |
| Lights flicker or dim, connections warm | High-resistance connection |

## Critical Fixtures

Sometimes the fault cannot be fixed on this visit: a breaker keeps tripping, or a part must be ordered.
If the dark fixture is a **critical fixture** (for example, a security light, an exit path or a work area
the customer depends on), **never leave the site with it out unless you have discussed a plan with the
site manager.** Offer to take parts, or a whole fixture, from a less critical location (a back room or
a corner) to restore it until the repair is complete.

> **Safety check:** You find a parking-lot circuit with a tripped breaker. The site manager asks you to
> "just keep resetting it until it stays on." Name the hazards in that request. What do you do instead,
> who do you tell, and how do you handle the dark lot if it is a security concern?

## Key Takeaways
- The main faults are opens, shorts, ground faults, overloads and high-resistance connections; each has a typical symptom.
- Shorts make extremely high current instantly; overloads trip after a delay.
- Breakers and fuses protect wire, not people; GFCIs protect people by tripping at about 5 mA of leakage.
- Reset a breaker once at most; if it trips again, stop and report. Replace fuses only with the same type and rating.
- Many LED drivers switched together can cause inrush tripping.
- Never leave a critical fixture out without a plan agreed with the site manager.
