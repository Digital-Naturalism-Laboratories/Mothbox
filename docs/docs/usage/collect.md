---
layout: default
title: 4. Collect, Charge, and Copy
parent: Using Mothbox
nav_order: 4
---

# Collect, Charge, and Copy

## Checklist

- [ ] Collect the Mothbox, and write down any damage
- [ ] Switch ACTIVE off
- [ ] Copy the photos from the USB drive to your computer
- [ ] Copy them to a second place too
- [ ] Clear the USB drive and put it back
- [ ] Charge the battery

## Collect it

Take the target off first, then the box. Look for water inside the case, dirt on the target, and anything broken, and write it on your field sheet.

Then switch **ACTIVE off**, so the Mothbox doesn't wake up in your bag or while it charges. If it is awake, [turn it off](/docs/usage/modes/#turn-off) first. **On a DIY,** connect the pin labelled **P27** to **GND** with a jumper wire.

<img width="400" alt="The Active switch" src="https://github.com/user-attachments/assets/1e3fd093-79c2-479c-9cc8-8c40408beb15" />

{: .important }
> If the Pi's led lights are flashing green, the Mothbox may be saving a photo. Wait until it is asleep (led is red or off) before you turn off the battery, the SD card, or the USB drive. The light on the Raspberry Pi is **green** when it is awake and **red** when it is asleep.

## Copy your photos
{: #copy }

Unplug the **USB drive** from the Mothbox and put it in your computer. Your photos are in one folder for each night:

```
photos_backup_nastyMara/
    nastyMara_2026-12-27/
    nastyMara_2026-12-28/
logs_nastyMara/
```

A night's folder has the evening **and** the early morning after it, so one folder is one whole night.

1. Copy the folders into the project folder you keep for this work. See [What is a Project?](/docs/processing/projects/).
2. Copy everything to a **second place**, like another drive or a server.
3. Only then, delete the folders from the USB drive, eject it, and plug it back into the Mothbox.

### If there was no USB drive

The photos are on the SD card. There are two ways to get them:

* **Over wifi:** good for a few photos. In Debug mode, open **Photos** in the [web app](/docs/usage/phone_setup/) and download them one at a time. For whole nights, [copy them with rsync](/docs/usage/hacking/#copy-photos).
* **From the card:** they are in `/home/pi/Desktop/Mothbox/`, in the folders `photos` and `photos_backedup`. That part of the card is made for Linux, so Windows and Mac need extra software to see it: [Linux File Systems for Windows](https://www.paragon-software.com/home/linuxfs-windows/) (the free version is enough) or [anylinuxfs-gui for Mac](https://github.com/fenio/anylinuxfs-gui).

{: .note }
> When the SD card gets full, the Mothbox deletes its oldest photos, but only ones it has already copied to a USB drive or server. If it has no copies to delete, it stops taking photos.

## Charge it
{: #charge }

1. Make sure the battery's own switch is **ON**.
2. Plug in the **Mothbox charger**. Red means charging, green means full. It usually takes several hours. (About 6 hours for a full charge)

    <img width="500" alt="Charger with a red light, and with a green light" src="https://github.com/user-attachments/assets/89c8d0fb-9d72-4c14-9f52-55b8ca5f633e" />

<img width="500" alt="A Mothbox charging" src="https://github.com/user-attachments/assets/e69c277b-6307-4610-b9fa-30587b3bcec1" />

* For common **Talentcell batteries**, 12 V batteries use the **black** charger, and 24 V batteries use the **white** one. Not sure? [See how to tell them apart](/docs/usage/troubleshooting/#battery-voltage).
* Don't charge batteries that are connected to each other in parallel. [Here is why](/docs/usage/troubleshooting/#parallel).

## What's next?

Go to [Refining Data](/docs/processing) to find out what you caught!
