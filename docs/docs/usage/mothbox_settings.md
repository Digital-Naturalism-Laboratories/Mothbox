---
layout: default
title: Mothbox Settings
parent: 6. All the Settings
grand_parent: Using Mothbox
nav_order: 1
---

# Mothbox Settings
{: .no_toc }

These are in the same order as on the settings page. They are used the next time the Mothbox starts.

* TOC
{:toc}

## Time and place

<img width="600" alt="Time and place settings" src="/assets/images/usage/settings_time.png" />

* **Timezone:** the official name of your time zone, like `America/Panama`.
* **Set the clock automatically:** leave this on. The Mothbox gets the time from the internet or a GPS when it can.
* **Manual clock time:** a time to set once, when the Mothbox starts.

### All the ways to set the clock
{: #clock }

1. **With your phone (the best way).** Open **Clock** in the [web app](/docs/usage/phone_setup/#check-the-clock) and press one button.
2. **From the internet.** When the Mothbox is on a wifi with internet, it sets its own clock. You only need the right time zone. In the field, your phone can be that wifi: turn on its hotspot, and add its name and password under [WiFi](#wifi). The Mothbox image also knows a wifi called `DINALAB` with the password `iloveyardpigs` (named for our beloved agoutis outside), so a phone hotspot with that name and password works right away. The Mothbox must be in Debug mode.
3. **With a GPS,** if you added one and turned it on under [Device](#device).
4. **On the SD card, with the editor page.** Set **Set the clock automatically** to No, and press **Use Right Now Plus 2 Minutes**. Save, eject the card, and start the Mothbox when that time comes.
5. **In the settings file, by hand.** Change `autoSystemTime` to `False`, and type a time after `manualTime`, like `2026-12-27 19:30:00`. Choose a time a few minutes from now, and start the Mothbox at that moment.

    <img width="600" alt="autoSystemTime and manualTime in the settings file" src="https://github.com/user-attachments/assets/c8391547-eee3-4fec-adef-c302f41e90b1" />
6. **From a terminal.** [Log in with SSH](/docs/usage/hacking/#ssh) and run:

    ```
    sudo python3 /home/pi/Desktop/Mothbox/SetTimeandDate.py "2026-12-27 19:30:00"
    ```

With 4 and 5, the Mothbox uses the time once, and then turns the automatic setting back on. Otherwise it would live the same day again every time it starts.

## Schedule

<img width="600" alt="Schedule settings" src="/assets/images/usage/settings_schedule.png" />

* **Days** and **wake-up hours:** when it wakes up, on a 24-hour clock.
* **Minute past the hour:** 0 means exactly on the hour. You can add more than one under *Advanced*. For example, minutes 0 and 30 with hours 19 and 21 run at 19:00, 19:30, 21:00, and 21:30.
* **Capture window length:** how long it runs each time. If the next one starts less than 5 minutes after this one ends, they run as one long one.
* **Minutes between photos:** normally 2. More photos use more battery and space.
* **Minutes between backups:** how often it copies new photos to the USB drive. It always does one last backup at the end.

Days after midnight count as their own day. If you want a whole Friday night, choose Friday for the evening hours and Saturday for the early ones. The simplest is to run every day.

On a Pro with **U1** on, the [switches](/docs/usage/modes/#switch-schedule) decide the days and hours instead.

## Identity

<img width="600" alt="Identity settings" src="/assets/images/usage/settings_identity.png" />

The name of your Mothbox. It is on the screen, on every photo, and on every folder.

* **Auto-generate name:** the Mothbox [makes its own name](/docs/usage/modes/#name). Turn this off to use yours.
* **Mothbox name:** your own name. Use only letters, numbers, hyphens, and underscores. Give every Mothbox a different name, or you won't be able to tell their photos apart.

In the settings file, change `autoname` to `False`, and type your name after `name`.

## Device

<img width="600" alt="The first Device settings: hardware, clock battery, GPS, and device type" src="/assets/images/usage/settings_device.png" />

What your Mothbox is made of. This is written into every photo, so you always know which lights, target, and camera took it.

* **Mothbox hardware:** leave it on Auto-detect. Only change it if the bottom of the screen says PRO on a DIY, or the other way around.
* **Clock battery (coin cell):** choose the one that is really in your Mothbox. See the warning below.
* **GPS module installed:** turn this on only if you added a GPS. Without one, it makes every start about 10 seconds slower.
* **Device type:** choose the standard Pro or DIY, or press **Customize this device** if you use other lights, targets, or sensors. It shows the Pro until you choose, so if you have a DIY, pick it here.
* **Power source:** battery, grid, or solar, and which model. The Mothbox uses the battery's voltages to work out the percentage on its screen.

{: .warning }
> **Never charge a regular coin cell.** A CR2032 is not rechargeable, and it can swell or leak if you set it as rechargeable. Rechargeable cells are called ML2020 or ML2032. The name is printed on the metal.

### Low battery shutoff
{: #low-battery }

<img width="600" alt="Low battery shutoff settings, turned on" src="/assets/images/usage/settings_shutoff.png" />

This is **off** normally, and most people should leave it off. Batteries like the TalentCell already protect themselves, and so do most solar charge controllers.

Turn it on if your battery has no protection of its own, like a car battery. Running one of those empty can ruin it. (New in firmware 6.2.2.)

* **Turn off below:** when the battery stays under this voltage for about 3 minutes, the Mothbox finishes its photos and last backup, and turns itself off.
* **Run again at:** it starts taking photos again when the battery is back to this voltage. It looks every time it is scheduled to wake up. A battery's voltage goes up a little when nothing is using it, so this number must be clearly higher than the first one.

| Your battery | Turn off below | Run again at |
|:--|:--|:--|
| 12 V lithium-ion | 9.0 (the normal setting) | 10.5 (the normal setting) |
| 12 V car battery (lead-acid) | about 11.8 | about 12.4 |

If you use a car battery, change both numbers. 9 volts is already low enough to damage it.

Good to know:

* It needs a voltage sensor. Every Mothbox Pro has one. A DIY only has one if you added an INA260.
* It never turns off a Mothbox in Debug or Party mode, so don't leave it in those modes on a battery you want to protect.
* A sleeping Mothbox still uses a little power. If nothing is charging the battery, don't leave it connected for weeks.

In the settings file, these are `bat_shutoff`, `bat_shutoffVolts`, and `bat_restartVolts`.

## WiFi

<img width="600" alt="WiFi settings" src="/assets/images/usage/settings_wifi.png" />

Type the name and password of a wifi network, and the Mothbox joins it at the next start in Debug, Party, or HI POWER mode. It remembers that network, and these two boxes go back to the examples.

The network needs a password: open networks don't work here.

## HI POWER and Cloud upload

These are for a Mothbox that is always plugged in. See [Mothbox Station](/docs/usage/station/).

## Web app

When you can open the Mothbox's pages from a phone:

* **In Debug mode only:** the normal setting.
* **In Debug and HI POWER:** useful for a Mothbox far away, but anyone on the same wifi can open the pages for as long as it runs. Only use this on a network you trust.
* **Off:** never. You can still change it back [on the SD card](/docs/usage/phone_setup/#sd-card).

You can also set a **PIN** of 4 to 8 digits, on the **Web app PIN** page. Without one, anyone near a Mothbox in Debug mode can change its settings. That is normally fine, because you are standing next to it. [Forgot your PIN?](/docs/usage/troubleshooting/#pin)
