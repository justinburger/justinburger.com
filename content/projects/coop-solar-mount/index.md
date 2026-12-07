---
title: "Coop Solar Panel Mount"
summary: "A 3D printed mount that puts a chicken door's solar panel on welded wire and swivels on two thumb knobs, so it can be pointed at the sun again every time the coop moves."
repo: "coop-solar-mount"
weight: 40
image: "flat.png"
imageFit: "contain"
---

The automatic door on our chicken coop is powered by a small solar panel on a long cable, and the coop gets moved around the farm. This mount clamps onto the coop's welded wire with two plates and four screws, without cutting a wire, and swivels on two thumb knobs so the panel can be pointed at the sun again each time the coop moves.

The panel's own mounting ears are not used. Four clips hold it by its plastic rim, so a broken ear can be cut off and forgotten.

It is the companion to the [Coop Door Adapter](/projects/coop-door-adapter/), which mounts the door itself on the same wire.

{{< pair "aimed.png|The mount on welded wire with the panel swung 60 degrees to one side and tilted 45 degrees" "back.png|From behind: the arm's fork, the turret, the cradle's two lugs and both thumb knobs" >}}

> **Status on 6 December 2026: designed and sliced, not yet printed.** The panel was measured from tape photos, not with calipers, which is why it is held by sliding clips. The models pass their checks in CAD: no two parts share space, every screw reaches its insert, and the panel swings through its whole range without touching anything.

## How it works

- **Wire clamp.** One plate goes in front of the wire and one behind. Four M3 screws pass through mesh openings into heat-set inserts. Two bosses on the back plate sit inside mesh openings, so the mount cannot slide along the wires.
- **Pan.** A turret turns in a fork at the end of the arm, about a vertical screw. A printed knob underneath is the nut. Tightening it squeezes the fork onto the turret.
- **Tilt.** The cradle tilts on the turret's upright the same way, with its knob behind the panel.
- **Panel.** The panel lies on a flat cradle. Each clip slides on a slot toward the panel's edge and rocks on its heel as its screw is tightened, so it comes down on the rim whatever the panel's exact width and thickness.

## Where it can point

A script in the repository swings the panel through 6,405 poses and looks for anything touching. The panel is free for 97 degrees either side of straight out, at every tilt from upright to 15 degrees past face up.

![Map of pan against tilt: free from 97 degrees left to 97 degrees right and from upright to past face up](reach.png)

It reaches every direction on its own side of the wire, and straight up. It cannot look back through the wall it is mounted on.

## At a glance

| | |
|---|---|
| **Made for** | The solar panel of a Run-Chicken automatic door: about 121 x 75 mm and under 3 mm thick |
| **Panel sizes it takes** | 71 to 79 mm wide, 2 to 4 mm thick, any length from about 100 mm up |
| **Mounts on** | 1/2 x 1 in welded wire. No wire is cut |
| **Aiming** | Two thumb knobs, no tools |
| **Printing** | ASA, no supports, two plates, about 6 hours and 144 g of filament |
| **Hardware** | 12 heat-set inserts, 10 M3 screws, 4 washers |

The repository has the Python source, the STL files and a ready-to-print Bambu Studio project.
