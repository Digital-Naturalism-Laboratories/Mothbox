---
layout: default
title: 8. Hacking Your Mothbox
parent: Using Mothbox
nav_order: 8
permalink: /docs/usage/hacking/
---

# Hacking Your Mothbox
{: .no_toc }

There is a full Linux computer in your Mothbox, and it's all yours. This page is for people who are comfortable typing commands in a terminal. You don't need any of it for normal use.

* TOC
{:toc}

## Before you start

1. Put the Mothbox in [Debug mode](/docs/usage/modes/), so it stays awake with its wifi on.
2. Put your computer on the same wifi as the Mothbox, or join the Mothbox's own wifi (`mothbox-` and its name).
3. Find its address:

| You are on | Address |
|:--|:--|
| Your own wifi, with one Mothbox | `mothbox.local` |
| Your own wifi, with several Mothboxes | The number on its screen, like `192.168.1.37` |
| The Mothbox's own wifi | `10.0.0.1` |

The commands below use `mothbox.local`. Change it if yours is different.

Every Mothbox has the same login:

* user: `pi`
* password: `luna`

{: .warning }
> Everybody who reads this page knows that password too. If your Mothbox is on a network you share with people you don't trust, log in and change it with `passwd`.

## Log in with SSH
{: #ssh }

In the Terminal (Mac or Linux) or PowerShell (Windows):

```
ssh pi@mothbox.local
```

The first time, type `yes` to accept the connection. The password doesn't show while you type. SSH works in Debug, Party, and HI POWER modes.

If you see `REMOTE HOST IDENTIFICATION HAS CHANGED`, your computer remembers another device with that address. Forget it, and try again:

```
ssh-keygen -R mothbox.local
```

## See its desktop with VNC
{: #vnc }

VNC shows you the Mothbox's desktop and lets you use it with your own mouse and keyboard. The desktop only runs in **Debug** and **Party** modes.

1. Install a VNC viewer: [TigerVNC](https://sourceforge.net/projects/tigervnc/files/stable/1.15.0/) for computers, or RealVNC Viewer for [Android](https://play.google.com/store/apps/details?id=com.realvnc.viewer.android&hl=en&pli=1) and [iPhone or iPad](https://apps.apple.com/us/app/realvnc-viewer-remote-desktop/id352019548).
2. Connect to `mothbox.local`, and log in as `pi` with the password `luna`.

## Update the firmware from your computer
{: #update }

This copies the newest firmware from your computer to the Mothbox over wifi, and keeps your settings, photos, and name. Use it if your Mothbox already has **version 6** or newer. For anything older, [flash the new image](/docs/usage/first_boot/#flash-firmware) instead.

{: .important }
> Copy your photos off first, just in case.

You need `git` and `rsync`. Most Macs and Linux computers have both. On Windows, install [WSL](https://learn.microsoft.com/windows/wsl/install), and run these commands in its terminal. If WSL can't find `mothbox.local`, use the number on the Mothbox's screen.

**1. Download the firmware** to your computer:

```
git clone https://github.com/Digital-Naturalism-Laboratories/Mothbox_Firmware.git
cd Mothbox_Firmware
```

If you did this before, get the newest version with `git pull` in that folder instead.

**2. Copy the programs** to the Mothbox. Don't leave out the `/` at the end of each path.

```
rsync -av --exclude '__pycache__' \
  Mothbox_Unified/ pi@mothbox.local:/home/pi/Desktop/Mothbox/
```

**3. Copy the settings pages,** but not the settings themselves:

```
rsync -rltvO --no-perms --no-owner --no-group --rsync-path="sudo rsync" \
  --exclude mothbox_settings.csv --exclude camera_settings.csv \
  mothbox_custom_Unified/ pi@mothbox.local:/boot/firmware/mothbox_custom/
```

**4. Restart** the Mothbox:

```
ssh pi@mothbox.local sudo reboot
```

**5. Check it.** After about a minute, the new version number is at the bottom of the screen. You can also run the health check:

```
ssh pi@mothbox.local bash /home/pi/Desktop/Mothbox/scripts/setup_new_image.sh
```

It only looks, and doesn't change anything. Lines with `FAIL` need fixing, and it tells you how.

**Coming from a version before 6.2.0?** Run this once, so the Mothbox's wifi gets its own name, and then restart it:

```
ssh -t pi@mothbox.local sudo bash /home/pi/Desktop/Mothbox/webapp/setup_hotspot.sh
```

{: .warning }
> If you changed any of the Mothbox's programs yourself, updating replaces them with the new ones. Make a copy first.

## Copy lots of photos over wifi
{: #copy-photos }

This copies all the photos from the Mothbox to a folder on your computer:

```
mkdir -p ~/mothbox_photos
rsync -av --progress pi@mothbox.local:/home/pi/Desktop/Mothbox/photos/ ~/mothbox_photos/
rsync -av --progress pi@mothbox.local:/home/pi/Desktop/Mothbox/photos_backedup/ ~/mothbox_photos/
```

The second folder has the photos that are already on the USB drive too. If the copy stops halfway, run it again, and it carries on where it left off.

## What is where

| Place | What is in it |
|:--|:--|
| `/home/pi/Desktop/Mothbox` | The programs. `Scheduler.py` runs everything at start-up, and `TakePhoto.py` takes the photos |
| `.../Mothbox/photos` | New photos |
| `.../Mothbox/photos_backedup` | Photos that also have a copy somewhere else |
| `.../Mothbox/photos_test` | Test photos from the web app (except the default type, which goes in `photos`) |
| `.../Mothbox/logs` | A diary of everything it does |
| `/boot/firmware/mothbox_custom` | The settings. This is the part of the SD card you see on any computer |
| `/var/lib/mothbox/state` | Things the Mothbox keeps track of, like its name, its focus, and its next wake-up time. Don't edit these |

## Run things by hand

Log in with SSH, and go to the programs:

```
cd /home/pi/Desktop/Mothbox
```

| Command | What it does |
|:--|:--|
| `python3 Attract_On.py` | Turns the attractor lights on |
| `python3 Attract_Off.py` | Turns them off |
| `python3 TakePhoto.py` | Takes a photo, just like a scheduled one |
| `python3 UpdateDisplay.py` | Draws the screen again |
| `python3 scripts/whats_my_name.py` | Shows the Mothbox's automatic name |
| `ls logs` | Lists the logs |
| `sudo poweroff` | Turns it off safely |

{: .warning }
> `python3 Flash_On.py` turns the flash on until you run `python3 Flash_Off.py`. Turn it off within 30 seconds, because its LEDs overheat.

The logs are also in the [web app](/docs/usage/phone_setup/), where you can read or download them, and on the USB drive.

## Clone a Mothbox
{: #clone }

If you have 20 Mothboxes to set up, prepare one, and copy its SD card.

For the same settings on every box, it's faster to flash the normal image and [copy the two settings files](/docs/usage/settings/#the-same-settings-on-many-mothboxes). Clone when you changed more than settings, like your own programs.

1. Log in to the Mothbox and prepare it. This **deletes its photos and logs** and clears its name, so every copy makes its own. It asks before it changes anything.

    ```
    sudo bash /home/pi/Desktop/Mothbox/scripts/prepare_image.sh
    ```
2. Turn it off with `sudo poweroff`, and put its SD card in your computer.
3. **On a Mac,** use the tool in the firmware folder. It makes a small image that grows to fill any SD card. It only ever reads your card.

    ```
    brew install e2fsprogs
    sudo python3 imaging/clone_shrink_sd.py --out ~/Desktop/my_mothbox.img
    ```

    If your Mac says it can't read the disk, choose **Ignore**, never *Initialize*.

    **On Windows,** read the card to an image file with [Win32 Disk Imager](https://win32diskimager.org/). That file is as big as the whole card, so the cards you copy it to must be at least that big.
4. [Flash your image](/docs/usage/first_boot/#flash-firmware) onto the other cards.

{: .warning }
> The image has every wifi password the Mothbox knows. Don't share it if one of them is private.

## Share what you make

All the code is in [Mothbox_Firmware on GitHub](https://github.com/Digital-Naturalism-Laboratories/Mothbox_Firmware). If you make something good, send us a pull request! If something is broken, [open an issue](https://github.com/Digital-Naturalism-Laboratories/Mothbox/issues).
