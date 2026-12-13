---
title: "Microclimate Field Nodes"
summary: "Battery-powered LoRa sensor nodes for comparing microclimates around the farm: weather, soil moisture and wind, from 3D printed enclosures on two AA cells."
repo: "microclimate-nodes"
weight: 20
image: "node.png"
imageFit: "contain"
---

Battery-powered LoRa sensor nodes for comparing the microclimates around the farm: greenhouses, open ground, under trees, in the soil and in the wind. Four kinds of node share one board, one pair of AA cells, one radio packet, one gateway and one server, so any mix of them reports to the same place.

Each node is a printed ASA enclosure that clamps to a post and is designed to run for years on two lithium AA cells.

> **Status on 12 December 2026: the gateway and the first node are reporting. The rest is designed and sliced.** The gateway has been on WiFi since 9 December. The first node, a temperature and humidity node, has reported every five minutes since the evening of 12 December, on its battery. Put outdoors that night, it settled within about 1 °F of the farm's weather stations in 45 minutes. The four nodes and the gateway box are drawn, checked in CAD and sliced with no supports, every firmware build compiles, and the receive side passes its 49 tests. Printing of the weather node started on 29 November, and the other three nodes were added on 5 December. Sleep current and radio range are unmeasured, and the weather, soil and wind builds have not run on a board.

## Four nodes

| | Measures | With | Prints in | Costs about |
|---|---|---|---|---|
| **Weather** | Air temperature, humidity, sunlight, rain and sprinklers | SHT41, VEML7700 and a printed tipping bucket | 12.5 hours, 302 g | $44 |
| **Temperature and humidity** | Air temperature and humidity | SHT41 | 7 hours, 157 g | $34 |
| **Soil** | Soil water tension at two depths, and soil temperature | Two Irrometer Watermark sensors and a thermistor probe | 4 hours, 111 g | $125 with two sensors |
| **Wind** | Mean wind speed and a three-second gust | A printed three-cup rotor and a reed switch | 5 hours, 117 g | $30 |

{{< pair "th-post.png|Temperature and humidity node: a round pod with a cone roof over a louvred radiation shield" "soil-post.png|Soil node on a stake, three sensor cables running down to the ground" "wind-post.png|Wind node on a stake: three cone cups turning over the round pod" >}}

Every node reports one 22-byte packet every five minutes at 918 MHz, straight to one gateway.

## How it works

A node wakes, reads its sensors, sends its packet and goes back to sleep. The gateway listens all the time and forwards every packet over WiFi to a small ingest service, which checks it, stores the raw values and applies calibration when the data is read. From there the readings go to the same dashboards as the rest of the farm's monitoring. A sensors page shows a card for every node, with its temperature and humidity charted against the farm's weather stations, and its battery and signal over time.

Nodes are named on that page. A node keeps its four-character id for life. Its name and area are labels on the server, so they can change at any time without touching the node.

The gateway has its own printed box and is powered over its Ethernet cable. It reports its own WiFi signal every minute. On request it stops listening for a few minutes and surveys the whole 902 to 928 MHz band, to show how busy the nodes' channel is.

Nodes send raw sensor values. Calibration lives on the server, so correcting a node re-scales its whole history. The weather node sends a running count of bucket tips, so a lost packet never loses rain.

## The weather node

The first and largest node: air temperature, humidity, sunlight and falling water (rain or sprinklers), reporting every minute while it rains.

{{< pair "node-exploded.png|Exploded view of the seven printed parts: screen, funnel, bucket, body, lid, shield and sensor carrier" "node-section.png|North-south section through the funnel, the tipping bucket, the dry electronics pod and the radiation shield" >}}

Seven printed parts, no supports:

- **Funnel.** Exactly 100 cm², so 1 mm of rain is 10 mL. It carries the bucket, so the whole rain mechanism lifts out on two screws.
- **Bucket.** A tipping bucket on a 2 mm stainless pin with a magnet in each end. A Hall switch reads the magnets through the wall, so nothing passes from the wet side to the dry side.
- **Body.** A wet rain chamber on one side, a dry electronics pod on the other, a light tower, and two V-blocks for hose clamps.
- **Lid.** Closes the pod from below, where water cannot pool on the joint. It carries the board, the AA holder and the light sensor's mast.
- **Shield.** A roof cone and five louvres around the temperature and humidity sensor, with a carrier that snaps in so a sensor can be swapped without opening the pod.

## The temperature and humidity node

Where rain and sunlight are not needed, a round pod with a cone roof sits over the same radiation shield and the same sensor carrier as the weather node, so the two kinds read alike. It prints on one plate instead of two and has three bodies: one clamps to a stake, one hangs from above by an eye on its roof, and one screws to a wooden post. On the wood post body two rails are all that touches the wood, and the four screws sit above the roof, where a driver can reach them.

The sensor board slides into two rail slots on its carrier, and the carrier snaps into the bottom of the shield on two spring arms, so a sensor can be changed without opening the pod.

{{< pair "th-wood.png|The wood post body: a back plate on two rails, with its four screws above the roof" "carrier.png|The sensor carrier: the board in its rail slots, between the two spring arms that snap into the shield" >}}

## The soil node

Two Irrometer Watermark sensors, buried at two depths, and a sealed thermistor probe beside them. The reading is soil water tension in centibars, the unit irrigation guidance is written in, so it means the same thing in sand and in clay.

A Watermark is only a resistor, which suits a node on two AA cells: it reads the same at 2.7 volts as at 3.3 and draws nothing between readings. Direct current would corrode it, and wet soil joins every buried sensor to every other, so each one hangs between two pins of its own and is read with equal and opposite pulses a tenth of a millisecond long.

Each sensor cable comes up through a gland in the lid, straight into two lever connectors, so a sensor can be changed in the field with no tools and no solder.

## The wind node

A cup anemometer on the same round pod. The rotor is one printed piece, 140 mm across, with three cone cups. It turns on two small ball bearings at the top of a hollow tower, and a magnet in its base passes a reed switch once a turn. The node reports the mean speed and the fastest three seconds.

Two numbers are estimates until a node has run beside a reference station: the metres of wind per turn, and the speed at which the rotor starts to move, about 1 m/s.

Inside the two newest nodes, the soil node's lid and a section through the wind node:

{{< pair "soil-lid.png|The soil node's lid: six lever connectors in a rack over three cable gland nuts, the board behind them and the AA holder at the back" "wind-section.png|Section through the wind node: the rotor on its bearings at the top of a hollow tower, the reed switch on a mast inside it" >}}

## Why it is built this way

- **A star, not a mesh.** One hop covers the farm and a node is awake for about 0.2 seconds every five minutes. A true mesh needs relays that listen all the time, roughly 100 times the power.
- **Batteries, not solar.** At about 0.8 mAh a day a panel buys nothing, and lithium AAs are rated from -40 to 60 °C with nothing to charge.
- **Raw values on the air, calibration on the server.** A node never needs reflashing to correct a reading.
- **Every packet carries a keyed check.** Other LoRa traffic on the channel cannot write to the database.
- **One board and one packet for every kind of node.** A new sensor is a new lid and a firmware build. The gateway does not change.

## What comes next

The first temperature and humidity node is outdoors now, and its readings are being compared with the farm's weather stations.

Three weather nodes and the gateway get built first and run through a test table: the AA supply, sleep current under 25 µA, bucket volume, the light window and radio range. Thirty get ordered only after that, and then all thirty run side by side for 48 hours to measure their offsets.

The project is one repository: the enclosure CAD, the print recipe, the node and gateway firmware, the receive service and the build guide.
