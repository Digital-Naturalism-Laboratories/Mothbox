---
layout: default
title: 3. Deploy in the Field
parent: Using Mothbox
nav_order: 3
---

# Deploy in the Field

## Checklist
{: #checklist }

**Before you leave**

- [ ] The Mothbox is [set up and tested](/docs/usage/phone_setup/)
- [ ] The battery is full (the charger's light is green)
- [ ] A USB drive with free space is plugged into the Raspberry Pi
- [ ] Packed:
    - [ ] Mothbox,
    - [ ] target,
    - [ ] 4 arms,
    - [ ] 4 arm connectors (reusable zip ties, or bolts and nuts),
    - [ ] tree strap,
    - [ ] lens wipe,
    - [ ] field sheet
    - [ ] Security Chain and lock (if needed)

**In the field**

- [ ] ACTIVE is on and DEBUG is off
- [ ] Turn the battery on: two quick blinks, and the screen says STANDBY
- [ ] Close the box
- [ ] Attach the arms
- [ ] Hang the box
- [ ] Take off the front lid (or lens cap)
- [ ] Check that the camera window is clean and nothing can blow in front of the target
- [ ] Attach the target
- [ ] Fill in the field sheet

## Video

<iframe width="560" height="315" src="https://www.youtube.com/embed/4CIvh947Z08?si=dJNL0WZCyLDUA3Sx" title="Mothbox deployment video" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

## Pack

<img width="500" alt="Mothbox, target, arms, ties and strap" src="https://github.com/user-attachments/assets/b8afeb19-82d1-416e-8d16-596de11c22c9" />

Plug a USB drive into the Raspberry Pi. The Mothbox copies its photos there while it works.

<img width="400" alt="A USB drive plugged into the Mothbox" src="https://github.com/user-attachments/assets/c28f9bbf-ec5e-4501-be52-c4747b305b82" />

Put the front and back lids on to protect the box while you travel. For a long trip, switch the battery off.

<img width="400" alt="Putting a lid on the Mothbox" src="https://github.com/user-attachments/assets/cfd55cb9-fc28-42e4-a2fd-a72884074ca2" />

**Optional** add a packet of silica gel inside the box to keep it dry.

<img width="300" alt="Silica gel packets in a Mothbox DIY" src="https://github.com/user-attachments/assets/283e14c9-1908-43c5-a036-ab7a771751cf" />

## Wake it up and check it
{: #check }

1. Make sure **ACTIVE** is on and **DEBUG** is off. **On a DIY,** make sure no jumper wire is connected to GND.

    <img width="400" alt="Switching Active on" src="https://github.com/user-attachments/assets/ac3ea5bb-c053-4ee1-8e1d-a47077ea1839" />
2. Turn the battery on. If it was already on, turn it off and on again.
3. Wait about 20 seconds, and watch the lights:
    * **2 quick blinks:** everything is good!
    * **8 slow blinks:** the camera is not connected. Check its cable and try again.
4. A few seconds later, the screen shows **STANDBY** and the next time it will wake up. Check that this time is right.

    <img width="400" alt="Standby screen with the next wake time" src="/assets/images/usage/screen_standby.png" />

That's it. The Mothbox sleeps now, and wakes up by itself. You don't have to press anything else.

{: .note }
> If you start it during (or just before) a time when it is scheduled to run, it stays on and gets to work instead of going to sleep. The screen says ACTIVE.

## Hang it up

1. **Close the box.** Check all four corners. On a DIY, check all the clips, and that no wire is caught in the door.

    <img width="300" alt="Closing the corners of the Mothbox" src="https://github.com/user-attachments/assets/0bed8800-6852-4480-869f-f9aaca4d8d7f" />
2. **Attach the arms** to the bottom with 1/4" bolts and nuts, reusable zip ties, or rubber ties. With bolts, point them from the inside to the outside, so they don't block anything.

    <img width="300" alt="Attaching the arms with zip ties" src="https://github.com/user-attachments/assets/a3931995-0e85-4d3e-bd61-1565de0cdfb1" />
3. **Hang it** by its handle from a tree or a tripod, at least half a metre above the ground.

    <img width="300" alt="Strapping the Mothbox to a tree" src="https://github.com/user-attachments/assets/1ec05ccf-b905-480b-97af-09df16ad91c4" />

    Wrapping the strap once around the handle (the Margaret Technique) makes it more stable:

    <img width="300" alt="Strap wrapped around the handle" src="https://github.com/user-attachments/assets/172b3386-7b98-475f-a8a2-4ea301a5ae27" />
4. **Clear the view.** Leaves or tall grass between the box and the target will ruin your photos when the wind blows.

    <img width="400" alt="Leaves that will block the photos" src="https://github.com/user-attachments/assets/08951969-1e13-4a1c-9a98-ebb22cf233c8" />
5. **Take off the front lid.** On a DIY, take off the lens cap.

    <img width="300" alt="Taking the front lid off" src="https://github.com/user-attachments/assets/f39f2b19-dbcf-40ff-8454-4cfc47de52ec" />
6. **Clean the camera window** with a lens wipe if it is dirty.

    <img width="400" alt="Wiping the camera window" src="https://github.com/user-attachments/assets/d259a7ab-cee7-4045-a5bb-a467d8e17e51" />
7. **Attach the target.** Do this last, so it doesn't get muddy.

    <img width="400" alt="Attaching the target" src="https://github.com/user-attachments/assets/6fe5ae7e-4270-45d4-b4c7-fd30384b01f4" />

{: .warning }
> Don't look directly at the lights. UV light is very bright, but mostly invisible to your eyes. Looking at it for a long time can hurt your eyes or give you a headache. Wear eye protection if you work next to a running Mothbox.

## Fill in the field sheet
{: #metadata-sheet }

Your photos aren't useful if you don't know where they came from! Write down where and when you put each Mothbox. You will need this later, when you [refine your data](/docs/processing/species-lists/#field-sheet).

<img width="300" alt="Writing on a field sheet" src="https://github.com/user-attachments/assets/3e5fb55d-29c4-403d-9358-bbac697e2ceb" />

* [Fill it in online](https://docs.google.com/forms/d/e/1FAIpQLSdtyvTUa9q-wIMjUjjW5S2-CFNQKzcaZLGq95XJG2XJVAWLLg/viewform?usp=header)
* [Print a sheet to take with you](https://drive.google.com/file/d/1Qup4S7lnafGi4H0VY2vz-h7c9UYbge10/view?usp=drive_link)
* [A form already filled in for Panama](https://docs.google.com/forms/d/e/1FAIpQLSdtyvTUa9q-wIMjUjjW5S2-CFNQKzcaZLGq95XJG2XJVAWLLg/viewform?usp=pp_url&entry.1104269680=4.15&entry.843642143=White+felt+/+Fieltro+blanco&entry.123854981=programA+(19;21;23;2;4)&entry.953889331=Panama&entry.1661969381=1.5&entry.1081287715=Mothbeam+v2&entry.1268323211=internal+-+top+of+box&entry.766401184=Internal+USB)

## Many Mothboxes? Create an Inventory

If you have more than about 4, keep a inventory list of them. Field equipment gets lost, forgotten, or busted up. Here is [an example of how we organize ours](https://docs.google.com/spreadsheets/d/1W60RJSNnirpbALVyalLmYodYBUhqQkD_vb8ZOFOarns/edit?usp=sharing).
