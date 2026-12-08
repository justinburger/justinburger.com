---
title: "Coop Door Adapter"
summary: "A 3D printed adapter that mounts an automatic chicken door on welded wire: the mesh is clamped between two plates and the door hangs on six keyhole slots."
repo: "coop-door-adapter"
weight: 35
image: "assembled.png"
imageFit: "contain"
---

Automatic chicken doors are made to screw onto a wooden wall. Our coop's run has walls of 1/2 x 1 in welded wire, so this adapter gives a Run-Chicken door something to mount on.

It clamps the mesh between a 13 mm front plate and a 6 mm back frame with 12 M3 screws in heat-set inserts. The door hangs on six keyhole slots in the front plate. Loosen six screws and the door lifts off.

{{< pair "installed_front.jpg|The door hung on the printed adapter, on the welded wire of the coop" "installed_back.jpg|The adapter's back frame around the doorway, seen through the end wall of the run" >}}

> **Status on 7 December 2026: printed and installed on the coop.** The door's hole rows were estimated from photos, which is why the door hangs on keyholes.

{{< pair "assembled.png|The adapter on welded wire with the door fitted, shown translucent" "exploded.png|Exploded view: back frame, cut mesh, front plate and shelf, door" >}}

## How it works

- **The mesh clamp.** A doorway 17 openings wide by 11 tall is cut out of the mesh. The front plate goes on the door side and the back frame on the other. The 12 clamp screws pass from the back frame through mesh openings into inserts in the front plate, so the cut wire ends are trapped between the plates.
- **The door keyholes.** An M3 screw goes through each of the door's six holes into a round puck that carries an insert. The pucks drop into six entry pockets, the door slides 48 mm down onto a shelf, and the screws are tightened. Each slot's lip is clamped between its puck and the door.
- **Why keyholes.** The door's hole rows were measured from tape photos, which fix them only to within several millimetres. Fixed inserts would need about half a millimetre. Each keyhole takes its row anywhere in a 34 mm band.

![Section through a keyhole column: the channel behind the lip, a puck in each channel, the joints marked](section.png)

## Printed in pieces

The adapter is 244 x 361 mm, bigger than the printer's bed, so the front plate prints in four pieces and the back frame in two. Tongues on the top and bottom pieces enter recesses in the side legs, which keeps the door face flush across the joints. The back frame is cut at a different height from the front plate, so each back piece bridges a front joint.

A script in the repository drops a puck into every keyhole at 35 heights, 3 sideways positions and 5 screw gaps: 3,150 cases with no interference.

## At a glance

| | |
|---|---|
| **Made for** | The Run-Chicken T50, Eternal and Eternal+ door frame: 238.8 x 350.5 mm, six mounting holes in two columns |
| **Mounts on** | 1/2 x 1 in welded wire, about 3.5 mm thick where the wires cross |
| **Size** | 244 x 361 mm. Front plate 13 mm thick, back frame 6 mm |
| **Printing** | ASA, no supports, five plates, about 17 hours and 373 g of filament |
| **Hardware** | 20 heat-set inserts, 20 M3 x 12 screws, 6 washers |

The door's solar panel has a mount of its own: the [Coop Solar Panel Mount](/projects/coop-solar-mount/).

The repository has the Python source, the STL files and a ready-to-print Bambu Studio project.
