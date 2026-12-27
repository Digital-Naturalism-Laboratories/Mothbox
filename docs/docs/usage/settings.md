---
layout: default
title: 6. All the Settings
parent: Using Mothbox
nav_order: 6
has_children: true
has_toc: false
permalink: /docs/usage/settings/
---

# All the Settings

Most people only change the time zone and the schedule. This section explains everything else.

* [Mothbox Settings](/docs/usage/mothbox_settings/): time, schedule, device and battery, wifi, name, GPS, web app
* [Camera Settings](/docs/usage/camera_settings/): focus, exposure, file type, and freezing fast insects

Do you want a Mothbox that is always plugged in and sends you its photos? See [Mothbox Station](/docs/usage/station/).

## Where to change them

1. **With a phone or laptop (the best way).** Put the Mothbox in Debug mode, [connect to it](/docs/usage/phone_setup/#connect), and open Mothbox settings or Camera settings.
2. **With the editor page on the SD card.** The same page, without the Mothbox. [Here is how](/docs/usage/phone_setup/#sd-card).
3. **By editing the settings files yourself.** [See below](#csv).

On a Pro, you can also set the hours and days [with its switches](/docs/usage/modes/#switch-schedule).

| | Used from |
|:--|:--|
| Mothbox settings | The next time the Mothbox starts |
| Camera settings | The next photo |

**Stock settings** puts the original values back. Nothing changes until you press Save.

## The same settings on many Mothboxes

Set up one, then copy its **mothbox_settings.csv** and **camera_settings.csv** to the `mothbox_custom` folder on the other SD cards. Leave **Auto-generate name** on, so each Mothbox still gets its own name.

You can also [clone the whole SD card](/docs/usage/hacking/#clone).

## Edit the files by hand
{: #csv }

The settings are two plain text files. The web app and the editor page only change these files for you, and they check for mistakes, so use them if you can. But you can always edit the files yourself.

1. Put the SD card in your computer. It shows up as **bootfs**. Open the folder **mothbox_custom**.

    <img width="600" alt="The mothbox_custom folder on the SD card" src="https://github.com/user-attachments/assets/4098b3bb-121a-4e87-af5c-27c562362e06" />
2. Open **mothbox_settings.csv** or **camera_settings.csv** in a simple text editor, like Notepad or TextEdit.

    <img width="600" alt="The settings file in a text editor" src="https://github.com/user-attachments/assets/1df7534f-0458-4f7a-a0e2-fd031b1f8166" />
3. Each line is one setting: its name, its value, and an explanation, with commas between them. **Change only the value.** For example, the time zone:

    <img width="500" alt="Changing the time zone in the settings file" src="https://github.com/user-attachments/assets/608dca3a-48a4-47ac-b5c8-bf40392bd83f" />

    It must be one of the names in **timezone_list.txt**, which is in the same folder.
4. Save the file, **eject the card**, and wait until your computer says it is safe.

{: .warning }
> * Don't use Excel or Numbers. They rewrite the whole file in ways the Mothbox may not read.
> * Don't use a comma inside a value. Lists use semicolons, like `19;21;23;2;4`.
> * If something is wrong with the schedule, the Mothbox uses the normal value and shows **SCHEDULE ERROR** on its screen.

You can also edit the files on the Mothbox itself, over [SSH](/docs/usage/hacking/#ssh):

```
sudo nano /boot/firmware/mothbox_custom/mothbox_settings.csv
```
