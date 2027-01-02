---
layout: default
title: 9. Troubleshooting
parent: Using Mothbox
nav_order: 9
permalink: /docs/usage/troubleshooting/
---

# Troubleshooting
{: .no_toc }

Can't find your problem here? Look in the [GitHub issues](https://github.com/Digital-Naturalism-Laboratories/Mothbox/issues). Others may have had it too, and you can post your own and we will help you!

* TOC
{:toc}

# Starting and running

## It doesn't start at all

1. Check that the battery's own switch is on, and charge the battery.
2. Push the SD card all the way in.
3. New Raspberry Pi? [Reset its bootloader](/docs/usage/first_boot/#bootloader).
4. [Flash the SD card](/docs/usage/first_boot/#flash-firmware) again, or try another one. Save your photos from it first.

## It turns on and right off again

That's normal in [Active mode](/docs/usage/modes/) when it isn't time to take photos yet. It checks everything, blinks twice, and goes to sleep. If you want it to stay awake, use Debug mode.

If the screen says **LOW BATTERY: OFF UNTIL**, the [low battery shutoff](/docs/usage/mothbox_settings/#low-battery) is on, and the battery needs charging.

If it turns off without any blinks, ACTIVE is off.

## It blinks twice quickly

That's great! It means that all its tests passed.

## It blinks EIGHT TIMES SLOWLY

Uh oh! The camera is not connected properly. Turn the power off, check both ends of the camera's cable, and turn it on again.

## It didn't take any photos

* **Was DEBUG still on?** There are no scheduled photos in Debug mode.
* **Is the time right?** Check the time zone and the clock on the screen.
* **Is the screen showing an alert?** See [what the alerts mean](/docs/usage/modes/#alerts).
* **Is the battery empty?** The lights use a lot of power. Charge it and try again.
* **Is there space?** When the SD card is full and there is no USB drive to copy to, it stops.

# Phone and wifi

## I can't find the Mothbox's wifi

* It must be in **Debug** mode. In Active mode, the wifi is off to save power.
* Wait 2 minutes after it starts.
* **It may have joined another wifi that it knows.** Then it doesn't make its own. The screen shows which one it's on.

## The page won't load
{: #the-page-wont-load }

* Turn **airplane mode on, then wifi on**. Phones like to go back to mobile data when a wifi has no internet.
* Type the whole address, with **http** and not https: `http://10.0.0.1`
* **On Android 17,** the browser needs a permission. In your phone's settings, open **Apps**, choose your browser, then **Permissions**, and allow **Nearby devices** (or Local network). You can also try another browser.
* On a school, office, or hotel wifi, devices often can't see each other. Use your own wifi, or take the Mothbox out of its range so it makes its own.

## I forgot the PIN
{: #pin }

Put the SD card in a computer, open the folder **mothbox_custom**, and open **mothbox_settings.csv** in a plain text editor (TextEdit or Notepad). Find the line that starts with `web_pin` and delete the numbers between the first two commas:

```
web_pin,1234, web app PIN...      before
web_pin,, web app PIN...          after
```

Save it, eject the card, and put it back.

# Clock and coin cell

## The clock is wrong, or the screen says CLOCK LOST

[Set the clock with your phone](/docs/usage/phone_setup/#check-the-clock), or in [one of the other ways](/docs/usage/mothbox_settings/#clock). If it happens again after the battery was off, check the coin cell.

## Coin cell alerts
{: #coin-cell }

A small coin cell keeps the Mothbox's clock running when the battery is off. Without it, the Mothbox forgets the time and doesn't wake up when it should.

There are two kinds, and [the setting](/docs/usage/mothbox_settings/#device) must match the one in your Mothbox. The name is printed on the metal:

* **Rechargeable:** ML2020 or ML2032. The Mothbox charges it.
* **Regular:** CR2032. It must **never** be charged, because it can swell or leak.

| Message | What to do |
|:--|:--|
| **NO CLOCK BATTERY** | Check that there is a cell, and that it's connected |
| **CLOCK BATTERY LOW** | Rechargeable: leave the Mothbox on in Debug mode for a while to charge it. Regular: replace it |
| **REGULAR CELL? NOT CHARGING** | The setting says rechargeable, but it looks like a regular cell, so the Mothbox stopped charging it. Check which one you have, and fix the setting |
| **CLOCK CHARGING NOT SET** | The Mothbox couldn't set up the charging. Restart it. If the message stays, [ask us](https://github.com/Digital-Naturalism-Laboratories/Mothbox/issues) |

# The screen

## The screen changed from nice letters to funky ones

Nice catch! This usually means that your SD card is failing. The Mothbox keeps running as well as it can, but save your photos, and replace the card (or at least format it and flash it again).

Before:

<img width="500" alt="Screen with normal letters" src="https://github.com/user-attachments/assets/0da85575-127e-4488-8c98-f64933e970d8" />

After:

<img width="500" alt="Screen with broken letters" src="https://github.com/user-attachments/assets/f84f26d5-69f3-4e8d-a986-1a1af44d4ae5" />

# Copying photos

## Copying takes forever on Windows

Windows is slow with thousands of small files on USB drives, because it doesn't use write caching for them. One 20 GB copy was going to take 9 days!

1. Open **Device Manager**, then **Disk drives**, and double-click the drive you are copying to.
2. On the **Policies** tab, choose **Better performance**. Leave the *Write-caching policy* box below it unchecked.
3. From then on, always use **Safely Remove** before you unplug it.

<img width="600" alt="Policies tab of a disk drive in Windows" src="https://github.com/user-attachments/assets/a8a85711-bdcc-4c14-9192-eca5a31378f6" />

# Hardware

## Fix broken parts with baking soda and super glue

Keep a little of both around. Put baking soda on the break, then add super glue. It turns rock-hard almost INSTANTLY, so you don't have to hold it in place.

<img width="300" alt="Baking soda and super glue" src="https://github.com/user-attachments/assets/a2fc7603-b2a2-42ce-9165-465758e0370b" />

You can build up layers to replace missing pieces:

<img width="500" alt="A corner repaired with baking soda and super glue" src="https://github.com/user-attachments/assets/0a5bd5fa-c67c-47e4-9a55-1be387e1a401" />

## Get rid of the red thing on your camera

These red covers protect the camera in the mail, but they stop it from focusing. Take them off!

<img width="250" alt="Red covers on new cameras" src="https://github.com/user-attachments/assets/2329cabd-5038-436e-8e9b-b97a66972d66" />

## Is my battery 12 V or 24 V?
{: #battery-voltage }

Look at the input voltage on the back. The 12 V battery says **12.6V**, and the 24 V battery says **29.4V**.

<img width="250" alt="Label of a 12 V battery" src="https://github.com/user-attachments/assets/36432054-2f1a-49eb-9b7a-0dd037ba86fb" /> <img width="250" alt="Label of a 24 V battery" src="https://github.com/user-attachments/assets/8a49168f-a0ba-4327-a3d6-c342dab99f40" />

*Left: 12 V. Right: 24 V.*

The side is different too. The 24 V battery has its voltages printed next to the sockets, and the raised frame around its switch reaches up to one of them:

<img width="250" alt="Side of a 24 V battery" src="https://github.com/user-attachments/assets/16a80455-3187-427f-a7a0-b890889471fe" /> <img width="250" alt="Side of two 12 V batteries" src="https://github.com/user-attachments/assets/56533cd4-4ff0-45e4-8995-3fe812877641" />

*Left: 24 V. Right: two 12 V batteries.*

12 V batteries use a **black** charger, and 24 V batteries use a **white** charger.

## Can I charge batteries in parallel?
{: #parallel }

No! Don't charge batteries from the wall while they are connected to each other in parallel. It can damage them.

You can use two or more batteries together to **power** a Mothbox (or charge the battery in it). Make sure they all start at the same charge level.
