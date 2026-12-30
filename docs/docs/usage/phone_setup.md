---
layout: default
title: 2. Set Up with Your Phone
parent: Using Mothbox
nav_order: 2
---

# Set Up with Your Phone

You can set up a Mothbox from a phone or laptop with a browser and you don't even need internet. The Mothbox makes its own web page, and your phone's browser opens them.

By default, this works while the Mothbox is in **Debug mode**  
* (Pro) Turn on both ACTIVE and DEBUG switches on,
* or for (DIY) connect P26 to GND.

## Connect
{: #connect }

### No Known Wifi
If the Mothbox doesn't know any wifi nearby, it makes its own, called `mothbox-` and its name. It has no password. The screen shows two codes:

<img width="400" alt="Screen with two QR codes: one for the wifi, one for the page" src="/assets/images/usage/screen_debug_hotspot.png" />

1. Turn **airplane mode on**, then turn **wifi back on**. Otherwise your phone may notice there is no internet and leave the Mothbox's wifi.
2. Scan **code 1** to join the wifi. If your phone asks whether to stay connected without internet, say yes.
3. Scan **code 2** to open the page, or type `http://10.0.0.1` or `http://mothbox.local` in your browser.

### Nearby Known Wifi
If the Mothbox **does** know a wifi that is in range, it joins that one instead, and the screen shows its name. Put your phone on the same wifi and scan code 2. On many networks `http://mothbox.local` works too.

<img width="400" alt="Screen that shows the name of the wifi the Mothbox joined" src="/assets/images/usage/screen_debug_saved_wifi.png" />

{: .note }
> * The wifi can take up to 2 minutes to appear after the Mothbox starts.
> * If the page never loads, see [Troubleshooting](/docs/usage/troubleshooting/#the-page-wont-load).

You are in when you see this (in this example our Mothbox's name is "NastyMara"):

<img width="280" alt="Home page of the Mothbox web app" src="/assets/images/usage/app_home.png" />

## Set the time zone and schedule

Open **Mothbox settings**.

* **Timezone:** tap **Use this computer's timezone** (on a phone, that is your phone's).
* **Schedule:** pick the days and hours. A chart shows what your schedule will do.
* Tap **Save**.

<img width="600" alt="The schedule in Mothbox settings" src="/assets/images/usage/settings_schedule.png" />

{: .note }
> * The default schedule is every night at **19:00, 21:00, 23:00, 2:00, and 4:00**, for **60 minutes** each capture window, with a photo every **2 minutes**. It's a good start if you're not sure.

New settings are used the next time the Mothbox starts. You will restart it at the end of this tutorial. Everything else on this page is explained in [Mothbox Settings](/docs/usage/mothbox_settings/).

## Check the clock

Having your clock set correctly is imperative to your Mothbox working. Open **Clock**. If the box and your phone don't agree, tap **Set the box's clock to this phone's time**.

<img width="280" alt="Clock page" src="/assets/images/usage/app_clock.png" />

When the Mothbox is connected to wifi with internet, it sets its own clock.

## Test the lights

Open **Light test** and tap each light on and off. **Don't look into the lights:** they are very bright, and ultraviolet (UV) light is mostly invisible. They turn off by themselves.

For the full show, try **Start Party Mode**. This also checks that your power supply can handle all the lights rapidly power cycling.

<img width="280" alt="Light test page" src="/assets/images/usage/app_light_test.png" />

## Take a test photo

Put the target on, open **Take a test photo**, and take one. It may focus first, so it can take a minute or two. Check that the whole target is in the photo, and that it is sharp.

<img width="280" alt="A test photo in the web app" src="/assets/images/usage/app_test_photo.png" />

## Shut it down, and turn Debug off
{: #finish }

1. Open **Restart or Shut Down** and choose **Shut down**. Wait until the screen says it is safe to unplug.

    <img width="400" alt="Screen that says Shut down, safe to unplug" src="/assets/images/usage/screen_shut_down.png" />
2. Switch **DEBUG off**, and leave **ACTIVE on**. On a DIY, disconnect the jumper wire.
3. Turn the battery off and on again. The Mothbox starts with your new settings, blinks **twice quickly**, and goes to sleep until its next time to run.

    <img width="400" alt="Standby screen, with the next wake time" src="/assets/images/usage/screen_standby.png" />

{: .important-title }
> Don't forget Debug!
>
> In Debug mode the Mothbox takes **no** scheduled photos, never sleeps, and empties its battery. Always turn Debug off before you deploy.

Now you are ready to [deploy](/docs/usage/deploy/)!

## No phone? Use the SD card
{: #sd-card }

The second best way: change the same settings on a computer, with the editor page that is on the SD card.

1. Shut the Mothbox down, take out the SD card, and put it in your computer. It shows up as **bootfs**.
2. Open the folder **mothbox_custom**, then open **mothbox_settings_editor.html** in Chrome or Edge.
3. Drag the file **mothbox_settings.csv** from the same folder onto the page.
4. Change what you need and press **Save**.
5. **Eject the card** and wait until your computer says it is safe. Pulling it out early can damage it.

There are more ways if you need them:

* [All the ways to set the clock](/docs/usage/mothbox_settings/#clock)
* [All the ways to turn the Mothbox off](/docs/usage/modes/#turn-off)
* [Edit the settings files by hand](/docs/usage/settings/#csv)
* [Set the schedule with the Pro's switches](/docs/usage/modes/#switch-schedule)
