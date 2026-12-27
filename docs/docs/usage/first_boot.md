---
layout: default
title: 1. First Boot
parent: Using Mothbox
nav_order: 1
---

# First Boot

You have a Mothbox, and now you need to give it life! The software that runs it is called the **firmware**. It lives on the SD card in the Mothbox's little computer (a Raspberry Pi).

If you got a Mothbox with an SD card already in it, charge the battery and skip to [Switch it on](#switch-it-on).

## Charge the battery

{: .warning }
> New batteries are often almost empty. If you connect one to the Raspberry Pi like that, the low power can scramble the Pi's bootloader, and then it won't start. Save yourself a headache and charge the battery first!

1. Make sure the battery's own switch is **ON**.

    <img width="500" alt="The battery's switch" src="https://github.com/user-attachments/assets/432c9f9b-1b2f-4d41-81d0-1e13591d5386" />
2. Plug in the **Mothbox charger**. Other chargers may look the same, but they will not charge it correctly.
3. Wait until the light on the charger turns from red to **green**. This can take several hours.

    <img width="500" alt="Charger with a red light, and with a green light" src="https://github.com/user-attachments/assets/89c8d0fb-9d72-4c14-9f52-55b8ca5f633e" />

## Flash the firmware
{: #flash-firmware }

You need an SD card (at least 16 GB) and a computer.

1. Download the newest [Mothbox image](https://drive.google.com/drive/u/0/folders/1o3aGB1MZUrNxRoGycFVw_ofUQehrjuqF). Since version 6, the **same image works on the Pro and the DIY**. If it is a .zip file, unzip it ([7-Zip](https://7-zip.org/download.html) can do that).
2. Install [Raspberry Pi Imager](https://www.raspberrypi.com/software/).
3. Put the SD card in your computer and open Raspberry Pi Imager.
4. Choose your Raspberry Pi (Raspberry Pi 5). For the operating system, scroll all the way down, choose **Use custom**, and pick the Mothbox image.

    <img width="500" alt="Use custom, at the bottom of the list in Raspberry Pi Imager" src="https://github.com/user-attachments/assets/520fc1cd-9f31-4f2e-8cb3-610de16be118" />
5. Choose your SD card as the storage.
6. If it asks about customisation settings, choose **No** (or skip it). The Mothbox image has its own settings.
7. Write it. This takes about 5 to 10 minutes.

When it is done, eject the card and push it all the way into the slot at the bottom of the Pi.

<img width="300" alt="Pushing the SD card into the Raspberry Pi" src="https://github.com/user-attachments/assets/bd77b567-ce00-4ab9-afe6-6e14f0ccf1ef" />

## Switch it on

1. Set the switches so the Mothbox stays awake and turns on its wifi. This is called [Debug mode](/docs/usage/modes/).
    * **On a Pro:** switch **ACTIVE** and **DEBUG** on.
    * **On a DIY:** connect the pin labelled **P26** to **GND** with a jumper wire.

    <img width="500" alt="The Active and mode switches on a Mothbox Pro" src="https://github.com/user-attachments/assets/e40ffce8-2d45-426c-b6f8-03134012c83c" />
2. Turn the battery on.
3. The first time, the Mothbox unpacks its disk to fill the whole SD card. **This takes a few minutes. Don't unplug it.** It blinks slowly once and shows this:

    <img width="400" alt="Screen that says First boot: unpacking disk" src="/assets/images/usage/screen_first_boot.png" />
4. After that, the screen shows how to connect your phone:

    <img width="400" alt="Debug screen with two QR codes" src="/assets/images/usage/screen_debug_hotspot.png" />

It's alive! Next: [set it up with your phone](/docs/usage/phone_setup/).

{: .note }
> A DIY without a display works the same way. You just can't see the messages, so give it about 5 minutes the first time.

## If the Pi won't start
{: #bootloader }

Some Raspberry Pis come from the factory without a working bootloader (the tiny program that starts the Pi). The Mothbox then does nothing, or the light on the Pi keeps blinking the same pattern. You can fix it with an SD card:

1. In Raspberry Pi Imager, choose **Misc utility images**, then **Bootloader (Pi 5 family)**, then **SD Card Boot**.

    <img width="500" alt="Misc utility images in Raspberry Pi Imager" src="https://github.com/user-attachments/assets/efb745df-a0e1-4d3c-8140-4ab83d22f651" />
    <img width="500" alt="Bootloader, Pi 5 family" src="https://github.com/user-attachments/assets/58530e68-9e36-42f6-8680-278d5754b06d" />
    <img width="500" alt="SD Card Boot" src="https://github.com/user-attachments/assets/1e9b36d7-123f-414b-806a-cf5af916eab4" />
2. Write it to an SD card and put that card in the Pi.
3. Turn the Pi on, and wait about 20 seconds until its light blinks green quickly.
4. Turn it off, put the Mothbox SD card back in, and start again.
