---
layout: default
title: 3. Process
parent: Refining Data
nav_order: 3
has_toc: false
permalink: /docs/processing/process
---

# Process
{: .no_toc }

Mothbot Process turns photos into insects. It finds every creature in your photos, cuts it out, groups the ones that look alike, and guesses what they are. No coding needed!

* TOC
{:toc}

## Install it
{: #install }

[Download the latest version](https://github.com/Digital-Naturalism-Laboratories/Mothbot_Process/releases/latest). Which file do you need?

| Your computer | File |
|:--|:--|
| **Mac** with an Apple chip (M1 or newer) | The `.dmg` |
| **Windows** | The `.zip` without "cuda" in its name |
| **Windows with an NVIDIA graphics card** | All the `cuda` files (`.zip.001`, `.002`, and so on). A much bigger download, but much faster. |
| **Linux** | All the `linux` files. This one is experimental. |

If your computer isn't in the list, you can [run it from the source code](/docs/processing/hacker/).

### Windows
{: #windows }

Unzip the file, open the folder, and double-click the program.

If you downloaded several files that end in `.001`, `.002`, and so on, put them all in one folder. Then open the `.001` file with [7-Zip](https://www.7-zip.org), which joins them for you.

<img width="730" height="140" alt="The Mothbot program in its folder on Windows" src="https://github.com/user-attachments/assets/c5e4805c-a42f-4746-8647-d3841fcc896f" />

### Mac
{: #mac }

1. Open the `.dmg`, and copy `Mothbot.app` into your **Applications** folder.
2. Double-click Mothbot. **It will refuse to open!** That's normal.

    <img width="504" height="241" alt="The warning on a Mac" src="https://github.com/user-attachments/assets/aa225223-7871-4e00-8c2d-7628380ac381" />

3. Go to **System Settings > Privacy & Security**, scroll down, and press **Open Anyway**. You only do this once.

    <img width="400" height="357" alt="The Open Anyway button" src="https://github.com/user-attachments/assets/849f9a4f-83e0-40e0-b6fb-4111ef445c8d" />

### Start it

If you're using a laptop, plug it in. Processing is much slower on battery.

Double-click the program, and it opens as a page in your web browser. The first time can take a few minutes. It still works on your own computer, and your photos stay there.

When you are done, press **Quit Mothbot** at the top right.

## Process everything automatically
{: #automatic }

This is what we do nearly every time.

<img width="1400" height="687" alt="The Setup page of Process, with three nights ticked" src="/assets/images/refining/process-setup.png" />

1. Press **Pick a Folder** and choose your project folder. You can also paste its address into **Folder Path**. ([What is a project?](/docs/processing/projects/))
2. Check the line below it: "**Tucson** will become a project". Is that the right folder?
3. Tick the nights you want, or press **Select what needs work**.
4. Optional: under **Additional Processing Files**, choose your [species list and your field sheet](/docs/processing/species-lists/). Without them, it uses a list of all the insects in the world, and asks you for the location later.
5. Press **▶ Process all steps automatically**.

It goes through the five steps below. The top of the page shows the step it's on, and **Stop Current Run** stops it.

<img width="1400" height="1001" alt="Process while it is detecting insects" src="/assets/images/refining/process-detect.png" />

How long does it take? That depends on your computer, the number of photos, and most of all on the number of insects. If it is much slower than the time it shows, close your other programs or restart your computer.

### It says the run is paused
{: #paused }

If you didn't choose a field sheet, it stops before step 4, because only you know where the Mothbox was.

<img width="1400" height="271" alt="The message that the automatic run is paused at Insert Metadata" src="/assets/images/refining/process-paused.png" />

Fill in [Insert Metadata](#metadata) and press the button. Then open the **Insert Exif** tab and press that button too.

In a hurry? You can already look at your insects in [Classify](/docs/processing/classify), and come back for this later.

### What is finished?

The list on the **Setup** tab shows how far every night is. The five letters are the five steps: **D**etect, **C**luster, **I**D, **M**etadata, and **E**xif.

<img width="1400" height="352" alt="The list of nights, all of them done" src="/assets/images/refining/process-done.png" />

## Add new nights later
{: #new-nights }

Copy the new folders into your project, pick the project again (or press **↻ Refresh**), press **Select what needs work**, and process. The nights you already did are not touched.

When you open the project in Classify, it tells you there are new sessions. Press **Add**.

## One step at a time
{: #steps }

Every step has its own tab, with more options. Detect, Cluster, and ID must be done in that order. Tick the nights you want on the **Setup** tab first.

### 1. Detect
{: #detect }

Finds the insects in your photos and cuts them out. It uses **Anybug**, a model we trained ourselves on insects from many countries.

* **Detection Model:** leave it at the default. `Anybug-MixedNano` is smaller and faster, but misses more. With **Browse**, you can use [your own model](/docs/processing/process/hacker/trainingAI/).
* **Yolo processing img size:** leave it at 1600.
* **Overwrite any previous Bot Detections:** looks for the insects again in photos that were already done. Switch it off to continue a run that was stopped.
* **Delete old detection patches if using new model:** normally off, so you can still compare with the older results.

{: .warning }
> Did you already identify insects in a night? Then don't run Detect on it again, unless you want to start over. Your identifications belong to the insects from the old run. They aren't deleted, but the new run starts without them.

### 2. Cluster Perceptually
{: #cluster }

Puts insects that look alike in the same group, called a **cluster**. It also tries to find photos of the same animal that sat there for a while. In Classify you can then name a whole cluster at once, which saves an incredible amount of time.

It uses an open model called [DINOv2](https://github.com/facebookresearch/dinov2) to compare how insects look, and [HDBSCAN](https://hdbscan.readthedocs.io) to make the groups.

### 3. ID
{: #id }

Guesses what every insect is, with an open model called [BioCLIP](https://imageomics.github.io/bioclip/).

<img width="1400" height="1001" alt="The ID page with its options" src="/assets/images/refining/process-id.png" />

* **How deep to identify:** we use **order** (is it a beetle, a moth, or a fly?), and that works well anywhere. The deeper you go, the more mistakes it makes. If you have a short list of the species you expect, you can try family or deeper.
* **Species List:** the names it can choose from. [Make your own for your region](/docs/processing/species-lists/).
* **Blurriness threshold:** 100 identifies everything. Around 70 to 80 skips most of the pictures that are too blurry to tell, and almost none of the sharp ones.
* **Leave out insects that probably never come to light traps:** so it doesn't guess that something is a fossil or a head louse.
* **Identify Human Detections** and **Identify Bot Detections:** leave both on.

The first time you use a species list it takes longer, because the program has to prepare it. If it gives an error after you changed a list, delete the file with the same name that ends in `.pt`, and try again.

### 4. Insert Metadata
{: #metadata }

Connects the insects to what you know about the deployment, like where it was. This is what makes your photos useful for science!

**For many deployments:** choose **CSV File** and pick your [field sheet](/docs/processing/species-lists/#field-sheet). Every deployment gets its own row.

**For one deployment:** choose **Manual Entry**, tick the nights it is for, and fill in what you know.

<img width="1400" height="892" alt="The form to fill in the metadata by hand" src="/assets/images/refining/process-metadata.png" />

| Field | What to write |
|:--|:--|
| **Project** | Your name for all this work, like `Haystack` for a few deployments on Haystack Mountain |
| **Site** | A name for this exact spot, like `cabintree` |
| **Device** | The Mothbox's name. It's in the names of the folders and photos. |
| **Deployment** and **Collect Date** | The day you put it there, and the day you picked it up |
| **Height Above Ground** | In meters. A guess is fine. We usually write 1 or 1.5. |
| **Deployment Name** | Filled in for you |
| **Latitude**, **Longitude** | Decimal numbers, like `32.22` and `-110.97` |
| **Crew** | Who did it. We use initials. |
| **Habitat** | Like "cloud forest" or "degraded farmland" |
| **Attractor** and **its location** | What light you used, and where it was. For our Mothbeams, we write how the switches were set. |
| **Firmware** | The version in the corner of the Mothbox's screen |
| **UTC Offset** | The time zone. Search for "UTC" and the name of your place. |
| **Schedule** | When it was awake, in any words you like: "21-4, 59 minutes" or "Summer schedule" |
| **Notes** | "Rainy night", "Found it on the ground instead of on the tree", or "Most fun I've ever had using a Mothbox" |

{: .note-title }
> Copy and paste the location
>
> Paste latitude and longitude together (like `32.22, -110.97`) into one of the two boxes, and they are split for you. An easy way to get them: take a photo of the Mothbox with your phone when you deploy it, and look at the photo's location.

### 5. Insert Exif
{: #exif }

Writes the time and the location into the cut-out pictures themselves. If you upload one to [iNaturalist](https://www.inaturalist.org), it already knows where and when it was. Just press the button. Do step 4 first, or it doesn't know the location and gives an error.

### Pixel Mass (optional)
{: #pixel-mass }

How big are your insects? Some researchers use the area an insect covers in a photo as a clue to its weight. This tab isn't part of the automatic run.

<img width="1400" height="1097" alt="The Pixel Mass page" src="/assets/images/refining/process-pixel-mass.png" />

**Step 1: set the scale.** Click two points in the photo with a distance you know, type the distance in millimeters, and press **Apply Calibration**. On a Mothbox, the two arms go into the target 160 mm apart. If you already know the scale, type it in: a standard Mothbox Pro has about **26 pixels per mm**.

**Step 2: get better outlines (optional).** Detect already cuts out a rough outline of every insect by its color. Here, a slower AI model can make a cleaner one. You can choose between speed and quality.

## Use a newer model on old data
{: #newer-model }

When we publish a better model, you can process old nights again. The new results are added next to the old ones, and in Classify you choose which you see with **Detection run**. Your identifications stay with the old run.

## Something is wrong?
{: #help }

Press **Need help? Export a mini-dataset for debugging** at the bottom of the page. It makes a small zip in your Downloads folder, with your folders, your records, and one small photo from each folder. It changes nothing in your project.

Send it to us with a description of what happened, at INFO [ a t ] mothbox.org or in the [chat group](https://app.element.io/#/room/#mothbox:matrix.org). The zip can include your locations and the names of people who identified insects, so only send it to people you trust.

<img width="1400" height="316" alt="The box that exports a mini-dataset" src="/assets/images/refining/process-mini.png" />

## Next

Open your project in [Classify](/docs/processing/classify)! The button **🦋 Open in Mothbot Classify** takes you there.
