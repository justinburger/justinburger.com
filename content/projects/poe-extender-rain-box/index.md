---
title: "PoE Extender Rain Box"
summary: "A 3D printed enclosure that lets a small PoE extender live outdoors, on a wall or a pole, in heavy rain."
repo: "poe-extender-rain-box"
weight: 30
image: "closed.png"
imageFit: "contain"
---

The extender hangs from a printed DIN rail under a sloped roof with its ports facing down. Cables drop through slots in the floor, and a front cover lifts off on two captive thumbscrews so every port is in reach. There is no gasket to age and no hardware to buy for the box itself. It keeps water out by shape, the way a roof does.

{{< pair "closed.png|The rain box closed: sloped roof, front cover, two orange thumbscrews, three cables leaving at the bottom" "open.png|The rain box with the cover off: the extender hanging under the roof, three cables plugged in and running down through the floor" >}}

Version 1 has been printed, fitted with the extender and deployed outdoors (November 2026). The fits the design depends on are proven in plastic, not only in CAD.

## How it keeps the water out

The box is a small roofed porch, not a sealed case. Four things do the work:

- **A roof that sheds.** It slopes 12 degrees toward the front and overhangs the cover. A drip lip runs around the front and both sides, so water falls off the edge of the roof and never runs back along its underside.
- **Ports that face the ground.** The extender hangs from its own DIN clip with all four ports pointing down, so nothing can pool in a jack.
- **Cables that leave downward.** Each cable drops through its own slot in the floor and out past a skirt. Water running down a cable is running away from the box.
- **A vent that rain cannot see.** The cover stops 2 mm short of the roof so the box can breathe. An inner baffle hangs behind that gap, so air has to turn twice to get in.

![Section through the middle of the box with every feature labelled: mounting ear, printed DIN rail, extender, back plate, plug bay, cable floor, tie bar, roof, drip lip, cover, thumbscrew, skirt](section.png)

A script in the repository checks the claim. It shoots about a million straight lines from points all over the extender, in every direction, and keeps the ones that leave the box without touching it. The flattest line that escapes points 51 degrees below horizontal, so a raindrop would have to be travelling upward at 51 degrees or steeper to follow it in.

That is the limit of the claim. This box is for rain, including heavy and wind-driven rain. It is not sealed against a pressure washer, standing water, dust or insects, and it has no IP rating.

## At a glance

| | |
|---|---|
| **Made for** | The YuanLey 4-port PoE extender: 82 x 52 x 23 mm, four RJ45 ports on one long face, a DIN-rail clip on the other |
| **Size** | 133 mm wide, 56 mm deep, 170 mm tall (218 mm with the two mounting ears) |
| **Cables** | Four floor slots for cable up to 9.5 mm, open to the front, so cables with plugs already on go straight in |
| **Mounting** | Two #10 or M5 screws for a wall, or hose clamps or heavy cable ties for a pole |
| **Printing** | ASA, no supports, about 220 g of filament across three plates |
| **Hardware** | None for the box |

The repository has the CadQuery source, STL and STEP files, and a ready-to-print Bambu Studio project.
