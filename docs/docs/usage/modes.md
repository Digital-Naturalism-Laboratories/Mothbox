---
layout: default
title: 5. Modes, Switches, Lights, and Screens
parent: Using Mothbox
nav_order: 5
permalink: /docs/usage/modes/
---

# Modes, Switches, Lights, and Screens
{: .no_toc }

* TOC
{:toc}

## Modes

The switches decide which mode the Mothbox is in. It reads them when it starts, so **after you change a switch, restart the Mothbox** (shut it down first if it is awake, then turn the battery off and on).

| Mode | On a Pro | On a DIY | What it does |
|:--|:--|:--|:--|
| **Off** | ACTIVE off | P27 to GND | Keeps the Mothbox off! Not even a blink. For charging and storage |
| **Active** | ACTIVE on | No wires | Takes photos on schedule, and sleeps in between. While it sleeps, the screen says **STANDBY**. Wifi is off |
| **Debug** | ACTIVE + DEBUG on | P26 to GND | Stays awake with wifi on, so you can [set it up and test it](/docs/usage/phone_setup/). No scheduled photos. This is the mode that [runs the webapp](https://mothbox.org/docs/usage/phone_setup/) that lets you configure everything. |
| **Party** | ACTIVE + DEBUG + C1 on | Not available | Cycles through all the lights. Wifi is on |
| **HI POWER** | ACTIVE + HI on | [Manually toggle a setting](/docs/usage/station/) | Takes photos on schedule, but never sleeps and keeps its wifi on so it can upload them. For places with constant power and internet |

If DEBUG and HI are both on, DEBUG wins.

## Switches on the Pro

<img width="600" alt="The switches on a Mothbox Pro" src="https://github.com/user-attachments/assets/e40ffce8-2d45-426c-b6f8-03134012c83c" />

| Switch | What it does |
|:--|:--|
| **ACTIVE** | Turns the Mothbox on or off. It is next to the day switches |
| **DEBUG** | Debug mode (with ACTIVE) |
| **C1** | Party mode (with ACTIVE and DEBUG) |
| **HI** | HI POWER mode (with ACTIVE) |
| **U1** | Uses the hour and day switches as the schedule |
| **00 to 23** | Hours, for U1 |
| **Mo to Su** | Days, for U1 |
| **A1, A2, A3, EXT** | Nothing yet. They are free for you to [program](/docs/usage/hacking/) |

### Set the schedule with the switches
{: #switch-schedule }

No phone or computer needed:

1. Switch **U1** on. The Mothbox now ignores the schedule in its settings.
2. Switch on each **hour** you want it to run. It starts exactly on the hour and runs for 60 minutes. For a longer run, switch on the hours next to each other.
3. Switch on each **day** you want.
4. Restart it, and check the hours and days on the screen.

If no hours are on, it uses the normal schedule (19, 21, 23, 2, and 4). If no days are on, it runs every day. How often it takes photos still comes from the settings.

## Wires on the DIY

The DIY has no switches. Connect one pin to **GND** with a jumper wire instead:

* **P27 to GND:** Off
* **P26 to GND:** Debug
* **Nothing connected:** Active

<img width="400" alt="Jumper wires on a Mothbox DIY" src="https://github.com/user-attachments/assets/2d7b2d08-f826-42eb-a05b-cccbfc563dd1" />

## Turning it on

The Mothbox wakes up by itself when it's time to run. To wake it up yourself, **tap the little white button** on the Raspberry Pi, next to the SD card. The light on the Pi turns from red to **green**.

<img width="400" alt="Tapping the white button on the Raspberry Pi, with a green light" src="https://github.com/user-attachments/assets/62c6aacc-0cbf-4a50-8f81-31f8c3600ca8" />

Turning the battery off and on again works too.

## Turning it off
{: #turn-off }

**The best way:** in the [web app](/docs/usage/phone_setup/#finish), open **Restart or shut down** and choose **Shut down**. The Mothbox finishes what it's doing, and the screen tells you when it is safe to unplug.

**Other ways:**

* **Just wait.** In Active mode, it turns itself off when its session ends.
* **Switch ACTIVE off** (on a DIY, connect P27 to GND) and restart it. It turns itself off and stays off.
* **From a terminal:** [log in with SSH](/docs/usage/hacking/#ssh) and type `sudo poweroff`.
* **Hold the white button for 10 seconds,** until the light on the Pi goes from green to **red**. This works when you have no phone or when the Mothbox is stuck. It cuts the power without letting the Mothbox finish, so don't do it while it is taking or copying photos.

    <img width="400" alt="Holding the white button until the light is red" src="https://github.com/user-attachments/assets/473d935e-35dd-459f-8a58-6a6238ff8519" />
* **Switch the battery off.** This is the same as pulling the plug. It's fine when the Pi's light is red. When it is green, only do it as a last resort, because it can damage the SD card.

After any of these except the battery switch and Off mode, the Mothbox still wakes up for its next scheduled time.

## What the blinks mean

| Blinks | Meaning |
|:--|:--|
| **2 quick** | All good! Going to sleep, or waiting to start |
| **8 slow** | The camera is not connected |
| **1 long** (3 seconds) | First boot: it is unpacking its disk. Don't unplug it |
| **None** | It is in Off mode, or it is already running |

## The screen

<img width="500" alt="Active screen" src="/assets/images/usage/screen_active.png" />

It shows the Mothbox's name, the battery, when this session ends (or when it wakes next), the time of the last update, free space and photos on the SD card and USB drive, and the schedule. At the bottom are the mode, the location (if it has a GPS), and the firmware version.

The screen keeps its picture without power, so check **LAST UPDATE** to see how old it is.

### Alerts

A black bar at the bottom means something needs your attention:

<img width="500" alt="Screen with a Camera disconnected alert" src="/assets/images/usage/screen_camera_disconnected.png" />

| Message | What to do |
|:--|:--|
| **CAMERA DISCONNECTED** | Check the camera's cable, then restart |
| **PHOTOS STOPPED** | It should be taking photos, but isn't. Check the free space, then restart. If it comes back, look at the logs |
| **CLOCK LOST - SET TIME** | The clock lost power. [Set it with your phone](/docs/usage/phone_setup/#check-the-clock) |
| **NO CLOCK BATTERY** or **CLOCK BATTERY LOW** | [Check or replace the coin cell](/docs/usage/troubleshooting/#coin-cell) |
| **REGULAR CELL? NOT CHARGING** or **CLOCK CHARGING NOT SET** | The coin cell may not match your settings. [See coin cells](/docs/usage/troubleshooting/#coin-cell) |
| **SETTING ERROR: rtc_battery** | Choose the [kind of coin cell](/docs/usage/mothbox_settings/#device) again |
| **SCHEDULE ERROR: hour** (or another setting) | That setting has a mistake in it. The Mothbox uses the normal value until you fix it in [Mothbox Settings](/docs/usage/mothbox_settings/) |
| **LOW BATTERY: OFF UNTIL 10.5V** | The [low battery shutoff](/docs/usage/mothbox_settings/#low-battery) turned it off. Charge the battery. It runs again by itself at the next scheduled time after the battery reaches that voltage |
| **NO VOLTAGE SENSOR** | The low battery shutoff is on, but this Mothbox can't measure its battery. It keeps running without the protection |
| **SD FREE -- LOW!** | Copy your photos off, and check that the USB drive works |

## The Mothbox's name
{: #name }

Every Mothbox gives itself a name made of a describing word and an animal, in English or Spanish, like *DotingBruja* or *PrizeCrab*. It comes from the serial number of its Raspberry Pi, so it stays the same when you change the SD card. The name goes on every photo and folder. If you prefer your own, [change it in the settings](/docs/usage/mothbox_settings/#identity).
