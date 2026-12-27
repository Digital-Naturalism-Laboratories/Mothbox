---
layout: default
title: Camera Settings
parent: 6. All the Settings
grand_parent: Using Mothbox
nav_order: 2
---

# Camera Settings
{: .no_toc }

**Most people never need to change these.** The Mothbox focuses and measures the light by itself. Take a [test photo](/docs/usage/phone_setup/#take-a-test-photo) after every change to see what it did.

* TOC
{:toc}

## Calibration

* **Auto-calibrate:** normally on. The Mothbox focuses and measures the light, and uses the result for its next photos. When it's off, it only uses the focus and exposure you type in.
* **Re-calibrate every:** normally 600 seconds (10 minutes).

## Focus

<img width="600" alt="Focus settings" src="/assets/images/usage/camera_focus.png" />

* **Manual focus:** only used when auto-calibrate is off. The unit is diopters: 1 divided by the distance in metres. The page shows the distance in centimetres next to it.
* **Focus range:** normally 6 cm to 250 cm. If the camera focuses outside this range, for example on a moth sitting on the window, the Mothbox ignores it and keeps the last good focus. If you know how far away your target is, you can make this range tighter.
* **Autofocus mode, range, and speed:** leave these as they are.

## Exposure

<img width="600" alt="Exposure settings" src="/assets/images/usage/camera_exposure.png" />

Photos use a very short exposure and a bright flash, so insects that move don't smear.

* **Exposure time:** how long the photo takes, in millionths of a second. The camera has a minimum of about 870, and it uses that if you type something lower.
* **Analogue gain:** 1 to 16. Higher is brighter, but noisier. Auto-calibrate sets this for you.
* **Exposure compensation:** makes the automatic result brighter (above 0) or darker (below 0). **Try this first** if your photos are too bright or too dark.
* **Auto white balance:** normally off, so the colours are the same in every photo.

## Image

* **File type:** JPEG is best for almost everyone. PNG and BMP files are much bigger.
* **Flip the image vertically:** leave it on Auto, unless your photos are upside down.
* **HDR bracketing:** takes several photos with different exposures each time. 0 is off. 3 or more is how many photos it takes.

## Freezing fast insects (Pro only)
{: #pseudo-global-shutter }

<img width="600" alt="Freezing motion settings" src="/assets/images/usage/camera_freezing_motion.png" />

The camera reads its picture one row at a time, which takes about 0.4 seconds. An insect that flies during that time looks smeared or bent. With the **pseudo-global shutter**, the Mothbox turns its other lights off for about a second and a half and takes the photo in the dark. A flash of less than a thousandth of a second then freezes everything at once.

It is on by default. **Turn it off where it isn't really dark**, like next to street lights or at dusk. If it's too bright, the Mothbox notices and takes a normal photo.

* **Flash length:** 400 millionths of a second freezes moths and most flying insects. Shorter freezes faster ones, but makes noisier photos.
* **Ambient light limit:** how much other light is allowed before it takes a normal photo.
* **Extra exposure** and **Frame timing:** only change these if parts of your photos are dark or have bright bands.
* **Let the light sensor decide:** uses the Mothbox's light sensor to choose. Normally off.

The DIY always takes normal photos, because its flash can't switch fast enough.
