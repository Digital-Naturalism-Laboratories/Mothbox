---
layout: default
title: 7. Mothbox Station
parent: Using Mothbox
nav_order: 7
---

# Mothbox Station
{: .no_toc }

A normal Mothbox runs on its battery for a few nights, and then you go and get it. A **Mothbox Station** stays in one place for months. It's always connected to **power** and **internet**, and it sends you its photos every day.

It uses the same Mothbox and the same software, in a mode called **HI POWER**.

<img width="400" alt="A Mothbox station up on a pole at Manu Biostation in Peru" src="/assets/images/devblog/2026-04-19-03.jpg" />

*A station at Manu Biostation in Peru*

* TOC
{:toc}

## What you need

* **A Mothbox,** [set up and tested](/docs/usage/phone_setup/) the normal way first. A Pro is easiest, because it has a HI switch.
* **Power that never stops:** a wall socket, or a big solar system
* **Internet:** a wifi that reaches the Mothbox, or a network cable. A mobile router (4G or 5G) works too
* **A server or online storage** for the photos
* **A USB drive,** for a second copy on the spot
* **A coin cell in good condition,** so the clock survives power cuts

## 1. Connect the power

Plug the **Mothbox charger** into the charging port and leave it there. The battery stays connected and keeps the Mothbox going through short power cuts. Keep the charger and the plug out of the rain.

**Solar** connects to the same port. Our panels are 18 V, and at most 60 W ([more about solar](/docs/building/external_parts/powersources/)). A station never sleeps, so it uses much more energy than a normal Mothbox. Try it for a few cloudy days before you trust it. The **Status** page of the web app shows the voltage, the current, and how full the battery is.

<img width="400" alt="A solar panel connected to a Mothbox" src="https://github.com/user-attachments/assets/ea53d3fa-eea0-4b08-8bbd-a0d0955e9d77" />

In Mothbox settings, under **Device**, set the **power source** to Grid or Solar. The screen then shows the voltage instead of a battery percentage.

## 2. Connect the internet

* **Wifi:** type its name and password in [Mothbox settings](/docs/usage/mothbox_settings/#wifi), and restart the Mothbox. Do this where it can reach that wifi, and check that the screen shows the wifi's name in Debug mode.
* **Network cable:** plug it into the Raspberry Pi. It needs no settings.

The Mothbox connects **out** to your server, so you don't have to change anything on your router.

## 3. Choose the schedule

With power to spare, you can run all night. In Mothbox settings, press **Dusk to dawn**. Photos go faster than you think: a photo every 2 minutes for 11 hours is about 330 photos a night. Check that your internet can upload that many, and that your storage has room.

HI POWER follows the same schedule as Active mode, and waits in the dark in between.

## 4. Turn on HI POWER

* **On a Pro:** switch **ACTIVE** and **HI** on, and DEBUG off.
* **On a DIY:** in Mothbox settings, set **HI POWER always on** to Yes. This also works on a Pro without touching the HI switch.

Restart the Mothbox. The bottom of the screen says **HI POWER**. From now on it never sleeps, and its wifi stays on.

{: .warning }
> Don't run HI POWER from the battery alone. It empties the battery much faster than normal.

## 5. Set up cloud upload
{: #cloud }

<img width="600" alt="Cloud upload settings" src="/assets/images/usage/settings_cloud_upload.png" />

The Mothbox copies its new photos to your server, as a second backup next to the USB drive. Photos stay on the SD card until **every** backup you use has them. It works with most servers and online storage, for example your own server, a Hetzner Storage Box, Amazon S3, Nextcloud, Google Drive, or Dropbox.

{: .warning }
> Anyone who has the SD card can read your server password. Make a separate login for your Mothboxes that can only open **one folder**, so a stolen Mothbox can't reach your other files.

1. Open **Mothbox settings** and set **Upload to the cloud** to Yes.
2. Choose **how to connect**, and fill in the server, user name, and password. Choose SFTP or FTPS if you can. Plain FTP sends your password and photos unprotected.
3. Save, and restart the Mothbox.
4. Test it. [Log in to the Mothbox](/docs/usage/hacking/#ssh) while it's on your wifi and run:

    ```
    python3 /home/pi/Desktop/Mothbox/Cloud_Backup.py --test
    ```

    It says `TEST OK` and puts a small test file in your folder.

**Uploads only run in HI POWER mode.** The Mothbox uploads after each time it takes photos, and then tries again every 60 minutes while it waits. If your schedule has no breaks, set **When to upload** to *Any time*.

### What appears on your server

```
photos_backup_nastyMara/
    nastyMara_2026-12-27/
logs_nastyMara/
status_nastyMara.json
```

The **status** file is updated with every upload. It has the last upload, how many photos are still waiting, and the free space, so you can check from home that your Mothbox is alive.

### Example: Hetzner Storage Box

1. In Hetzner's console, make a **sub-account** that can only use one folder, and turn on **SSH support** for it.
2. In Mothbox settings, choose **SFTP**. Then fill in the host name that Hetzner shows for the sub-account, its user name (like `u12345-sub1`), and its password.

The log may say `No common hash found`. That's normal: Hetzner can't compare the contents this way, so the Mothbox checks each photo's name and size.

### Example: Google Drive, Dropbox, or OneDrive

These need you to log in with a browser, so do that part on your computer:

1. Install [rclone](https://rclone.org) on your computer, and run `rclone config` to connect it to your account. Give the connection a name, like `gdrive`.
2. Run `rclone config file` to see where it saved its settings. Copy that **rclone.conf** file to the `mothbox_custom` folder on the SD card.
3. In Mothbox settings, choose **rclone.conf** as the way to connect. As the folder, type the name and a folder, like `gdrive:moths`.
4. Test it as above.

## 6. Watch it from home

* **Look at the status file.** If the last upload is from today, your station is alive.
* **Look at a few photos** every week. A dirty window, a spider web, or a loose target is easy to see.
* **Open its web app** from the same network, if you allow it: in Mothbox settings, set **Web app on** to *Debug and HI POWER*. Only do this on a network you trust, and [set a PIN](/docs/usage/mothbox_settings/#web-app).
* **Log in with SSH.** It [works in HI POWER](/docs/usage/hacking/#ssh) too, from the same network.

Visit now and then to clean the camera window and the target, and to check for water and ants.

## When something stops

| What happens | What the Mothbox does |
|:--|:--|
| **The internet stops** | It keeps taking photos, and uploads them when the internet is back |
| **The power stops** | It runs on its battery. If that gets empty, it starts again by itself when the power is back |
| **The SD card gets full** | It deletes the oldest photos that are already on the USB drive or the server |
| **The server is full, or the password is wrong** | Photos wait on the SD card. Look in `Cloud_log.txt` under **Logs** in the web app |
