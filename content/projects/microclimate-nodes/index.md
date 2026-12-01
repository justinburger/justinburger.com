---
title: "Microclimate Field Nodes"
summary: "Thirty battery-powered LoRa weather sensors for comparing microclimates around the farm: temperature, humidity, sunlight and rain every five minutes, from a 3D printed enclosure on two AA cells."
repo: "microclimate-nodes"
weight: 20
image: "node.png"
imageFit: "contain"
---

Thirty battery-powered LoRa sensors that report temperature, humidity, sunlight and falling water (rain or sprinklers) every five minutes, so the microclimates around the farm can be compared: greenhouses, open ground, under trees.

Each node is one printed ASA enclosure about 120 mm across that clamps to a post and is designed to run for years on two lithium AA cells.

> **Status on 29 November 2026: printing has started, nothing is assembled yet.** The enclosures slice cleanly, both firmwares compile, and the receive side passes its 20 tests. No firmware has run on a board, so sleep current, sensors and radio range are unmeasured.

## At a glance

| | |
|---|---|
| **Temperature and humidity** | Sensirion SHT41 inside a louvred radiation shield |
| **Sunlight** | VEML7700 under a printed 0.8 mm white ASA window, at funnel-rim height so nothing shades it |
| **Rain and sprinklers** | 100 cm² funnel into a printed tipping bucket, about 0.3 mm per tip, counted by a Hall switch through the wall |
| **Reporting** | Every 5 minutes, every minute while the bucket is tipping |
| **Radio** | LoRa at 918.0 MHz, every node straight to one gateway (a star, not a mesh) |
| **Power** | Two lithium AA cells, about 0.8 mAh a day by estimate |
| **Cost** | About $44 per node with filament |
| **Printing** | About 12 hours and 295 g of white ASA per node, two plates, no supports |

## How it works

A node wakes, reads its sensors, sends one 22-byte packet and goes back to sleep. The gateway listens all the time and forwards every packet over WiFi to a small ingest service, which checks it, stores the raw values and applies calibration when the data is read. From there the readings go to the same dashboards as the rest of the farm's monitoring. The gateway has its own printed box and is powered over its Ethernet cable.

Nodes send raw sensor values and a running count of bucket tips. Calibration lives on the server, so correcting a node re-scales its whole history, and a lost packet never loses rain.

## The enclosure

{{< pair "node-exploded.png|Exploded view of the seven printed parts: screen, funnel, bucket, body, lid, shield and sensor carrier" "node-section.png|North-south section through the funnel, the tipping bucket, the dry electronics pod and the radiation shield" >}}

Seven printed parts, no supports:

- **Funnel.** Exactly 100 cm², so 1 mm of rain is 10 mL. It carries the bucket, so the whole rain mechanism lifts out on two screws.
- **Bucket.** A tipping bucket on a 2 mm stainless pin with a magnet in each end. A Hall switch reads the magnets through the wall, so nothing passes from the wet side to the dry side.
- **Body.** A wet rain chamber on one side, a dry electronics pod on the other, a light tower, and two V-blocks for hose clamps.
- **Lid.** Closes the pod from below, where water cannot pool on the joint. It carries the board, the AA holder and the light sensor's mast.
- **Shield.** A roof cone and five louvres around the temperature and humidity sensor, with a carrier that snaps in so a sensor can be swapped without opening the pod.

## Why it is built this way

- **A star, not a mesh.** One hop covers the farm and a node is awake for about 0.2 seconds every five minutes. A true mesh needs relays that listen all the time, roughly 100 times the power.
- **Batteries, not solar.** At about 0.8 mAh a day a panel buys nothing, and lithium AAs are rated from -40 to 60 °C with nothing to charge.
- **Raw values on the air, calibration on the server.** A node never needs reflashing to correct a reading.
- **Every packet carries a keyed check.** Other LoRa traffic on the channel cannot write to the database.

## What comes next

Three nodes and the gateway get built first and run through a test table: the AA supply, sleep current under 25 µA, bucket volume, the light window and radio range. Thirty get ordered only after that, and then all thirty run side by side for 48 hours to measure their offsets.

The project is one repository: the enclosure CAD, the print recipe, the node and gateway firmware, the receive service and the build guide.
