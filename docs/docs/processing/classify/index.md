---
layout: default
title: 5. Classify
parent: Refining Data
nav_order: 5
has_toc: false
permalink: /docs/processing/classify
---

# Classify
{: .no_toc }

The computer made a first guess for every insect. Now it needs a human! Mothbot Classify shows you thousands of insects at once, so you can check and name them quickly and accurately.

* TOC
{:toc}

## Open your project
{: #open }

1. Go to **[classify.mothbox.org](https://classify.mothbox.org)** in **Chrome or Edge**. Firefox and Safari can't open folders on your computer.
2. Type your name. All your identifications are saved under it, so always use the same one.
3. Press **Choose folder** and pick your [project folder](/docs/processing/projects/). You can also pick a folder with several projects in it, or a `_processed` folder that somebody sent you.
4. Allow your browser to view and edit the files.

It is a web page, but nothing is uploaded. It works on the files on your computer, and saves what you do in your project.

<img width="1400" height="389" alt="The start page of Classify, with a list of projects and sessions" src="/assets/images/refining/classify-home.png" />

Your projects are on the left. Click one to see its sessions. The numbers show how many insects were checked by a person, like `53/1,627`. Click a session to open it.

{: .note }
> We improve Classify often. To be sure you have the newest version, reload the page with **Ctrl + Shift + R** (**Cmd + Shift + R** on a Mac).

### New nights don't show up?
{: #new-sessions }

When you processed more nights, Classify says it found new sessions on disk. Press **Add**. Everything you already identified is kept. No message? Press the refresh button next to **Projects**.

{: .warning }
> **Never use "Reset project" for this.** Resetting erases every identification that anybody made in the project.

## Check your insects
{: #review }

<img width="1400" height="875" alt="A session in Classify, with two beetles selected and the buttons at the bottom" src="/assets/images/refining/classify-select.png" />

On the left, under **Machine identified**, are the groups that nobody has checked yet. Click one, like *Coleoptera*, and all the insects the computer thinks are beetles show up.

1. **Select insects.** Click one, or drag a box over many.
2. **Press a key:**
    * **A** to agree with the computer
    * **D** to give another name, or a more exact one
    * **E** if it's not something you want to count, like a smudge, a leaf, or a bad blur
3. They move to **Human reviewed**. Go on with the next ones!

Made a mistake? Press **Ctrl + Z** (**Cmd + Z** on a Mac).

### The fast way: whole clusters
{: #clusters }

Insects that look alike are in the same cluster. The colored label in the corner of each picture says which one, like `C41`.

* **Click the label** to select the whole cluster, then press **A** or **D**. You just named dozens of insects with one key!
* The small label next to it, like `.1`, is a smaller group inside the cluster. It's often the same animal in photo after photo.
* Press **C** to collapse the clusters, so you see one picture for each group and a number for how many are in it.

<img width="1400" height="912" alt="Collapsed clusters, with one picture for each group" src="/assets/images/refining/classify-collapsed.png" />

Look over a cluster before you agree with it, because the computer sometimes mixes two kinds. Select the ones that don't belong, and press **Uncluster** to take them out, or **Split cluster** to put them in a cluster of their own.

### All the keys
{: #hotkeys }

| Key | What it does |
|:--|:--|
| **A** | Agree with the name it has now |
| **D** | Identify: give it a name |
| **E** | Non-Target: not an insect you want to count |
| **T** | Tag |
| **K** | Mark checked: takes away the *Needs attention* tag |
| **C** | Collapse or open the clusters |
| **U** | Unselect everything |
| **Shift + A** | Select everything |
| **Ctrl + Z**, or **Cmd + Z** | Undo |
| **Space** | Open the details of the insect under your mouse |
| **Arrow keys** | Move to the next insect |
| **Shift + click** | Select everything up to here |
| **Ctrl + click**, or **Cmd + click** | Add one more to the selection |

There are buttons for all of this too, and **Reset** gives an insect its first, automatic name back.

## Give it a name
{: #identify }

Press **D** and start typing. You can use any level: an order, a family, a genus, or a species. A correct family is worth more than a wrong species!

<img width="1400" height="749" alt="Searching for a name" src="/assets/images/refining/classify-identify.png" />

The names come from your **species list**. To use another one, open the project and press **Change** next to **Taxa list**. Here is [how to make a list for your region](/docs/processing/species-lists/). If a name is missing, type all of it and add it yourself, for example with **Add Species**.

### The big insect orders
{: #orders }

Most of what you catch will be in one of these. They go from the most known species to the fewest.

| Order | What the name means | Who they are |
|:--|:--|:--|
| **Coleoptera** | sheath-wings | Beetles |
| **Lepidoptera** | scaly-wings | Butterflies and moths |
| **Diptera** | two-wings | True flies: mosquitoes, houseflies, and others |
| **Hymenoptera** | membrane-wings | Bees, wasps, and ants |
| **Hemiptera** | half-wings | True bugs: aphids, cicadas, stink bugs, and others |
| **Orthoptera** | straight-wings | Grasshoppers, crickets, and katydids |
| **Trichoptera** | hair-wings | Caddisflies |
| **Psocodea** | gnawing-forms | Bark lice and book lice, and their relatives the parasitic lice |
| **Blattodea** | cockroach-forms | Cockroaches and termites |
| **Odonata** | toothed-ones | Dragonflies and damselflies |
| **Neuroptera** | vein-wings | Lacewings, and relatives like antlions |
| **Dermaptera** | skin-wings | Earwigs |

### Not an insect? Non-Target
{: #non-target }

Press **E** for things you don't want to count. If you want to say why, press **D** and type `error blur` for a bad blur, or `error frass` for insect poop. You can make your own groups the same way, by typing something like `non-target/spiders`.

### You know it, but it has no name: Morphospecies
{: #morphospecies }

Maybe you keep seeing the same moth and don't know its species, or nobody does. Make it a **morphospecies**: a name you invent, like `FunkyBug`. Press **D**, type the name, and choose **Add morpho species**.

They are all collected under **Morphospecies** at the top of the page. There you can see everywhere one was found, choose its picture, link it to iNaturalist, and give it a real species name later.

## Change what you see
{: #layout }

<img width="320" height="429" alt="The layout options" src="/assets/images/refining/classify-layout.png" />

* **Grid columns:** fewer columns means bigger pictures.
* **Size threshold:** hides the smallest insects.
* **Taxonomic groups**, **Clusters**, and **Size:** how the insects are sorted. Switch some off to sort by the others first.
* **Clustered items first:** puts the insects without a cluster at the end.
* **Blurriness limit:** hides the blurriest pictures. Around 70 to 80 hides most of the bad ones, and almost none of the sharp ones.
* **Reverse order:** the smallest ones first, for example.

You can tick more than one session at the top left, to look at several nights together. If you processed a night more than once, **Detection run** chooses which results you see. Normally that is the newest.

{: .note-title }
> Clean up the blurry ones first
>
> Switch everything off except **Blurriness (blurriest first)**. Now the worst pictures are at the top. Drag over them and press **E**.

## Tags
{: #tags }

Press **T** to put a tag on an insect, without changing its name. There are three to start with, and you can make your own:

* **Multiple creatures:** there is more than one animal in the picture
* **Starred:** your favorites
* **Needs attention:** somebody should look at this again

You can filter by tag on the left, and the tags are in your exports.

<img width="1400" height="749" alt="The box to tag insects" src="/assets/images/refining/classify-tag.png" />

## Look closer
{: #details }

Point at an insect and press **Space**. You see the picture, the whole photo with a pink outline where the insect was, and the insect without its background.

<img width="1400" height="1031" alt="The details of a moth" src="/assets/images/refining/classify-detail.png" />

At the bottom is the **Identification history**: every name this insect ever had, and who gave it. The newest name from a person counts. If nobody has looked at it, the computer's guess counts. To go back to an older name, press **Use this**.

<img width="1400" height="185" alt="The identification history" src="/assets/images/refining/classify-history.png" />

## Say which device you used
{: #devices }

Do you have different kinds of Mothboxes, or data from other cameras too? Open the project, press **Devices**, and choose **Edit device types, power setups and deployments**. On the **Deployments** tab, you set the name and the type of the device for each deployment. This is saved in your exports, and you can filter by it.

<img width="1400" height="472" alt="Setting the device for each deployment" src="/assets/images/refining/classify-devices.png" />

## Next

* [Work with other people](/docs/processing/collaborate/) on the same insects
* [Export](/docs/processing/export/) your data

_Thanks to Chris Gould, Paula Te, and Paula's students at CIID for help with this documentation!_
