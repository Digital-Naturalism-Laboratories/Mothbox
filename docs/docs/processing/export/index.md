---
layout: default
title: 7. Export
parent: Refining Data
nav_order: 7
permalink: /docs/processing/export/
---

# Export
{: .no_toc }

Now for the best part: use your data! You can export at any time, also when you haven't checked everything yet.

All your exports are saved in your project, in `_processed/04_exports`.

* TOC
{:toc}

## A spreadsheet, for science
{: #darwin-core }

Classify exports a **Darwin Core CSV**. [Darwin Core](https://dwc.tdwg.org) is the standard way to write down where and when a species was seen, and databases like GBIF use it. You can open the file in Excel, Google Sheets, R, or Python.

* **A whole project:** open it, press **⋯**, and choose **Export DwC**.
* **Only the sessions you are looking at:** scroll down on the left, and press **Export Darwin CSV**.

There is one row for each detection. These are the most useful columns:

| Columns | What they have |
|:--|:--|
| `eventDate`, `eventTime`, `utcOffset` | When the photo was taken |
| `sessionID`, `deploymentID`, `deviceID`, `deviceType` | Which night, which deployment, and which Mothbox |
| `kingdom` to `species`, `morphospecies` | What it is |
| `identifiedBy`, `identifierType` | Who said so, and whether that was a person or a machine |
| `nonTarget`, `nonTargetCategory` | Whether it's something you didn't want to count, and why |
| `clusterID`, `trackID` | Which ones look alike, and which are probably the same animal |
| `tags` | Your tags |
| `taxaListDOI` | The species list you used |
| `filePath` | Where the picture is |

{: .important-title }
> Before you count
>
> One row is one insect **in one photo**. A moth that sat there all night is in the file many times! So don't add up the rows and call that the number of insects. Also check `identifierType`, so you know which names were checked by a person.

## A picture, for everybody
{: #visualization }

Make a picture out of your insects, for a poster, a talk, or your wall. In a session, press **Export Visualization**. For a whole project, it's in the **⋯** menu.

<img width="1400" height="875" alt="The visualization editor, with moths arranged in a circle by color" src="/assets/images/refining/classify-visualize.png" />

* **What goes in:** the insects you selected, or whole sessions. You can filter by group, leave out blurry ones, or use only one insect from each cluster.
* **Layout:** a **radial** circle, a **bar**, or a **shape**. For a shape, you give it a black and white image, and your insects fill it.
* **Sort by:** size, time, cluster, taxon, or color.
* **Scale, padding, and width:** too much empty space? Make the width smaller.

Press **Export PNG** to save it.

## A game level, for fun
{: #mothball }

[Mothball](https://digital-naturalism-laboratories.github.io/mothball/) is our little game where you roll up bugs into a bigger and bigger ball. You can play it with your own insects!

1. Open the visualization editor and choose your insects.
2. Press **Export game level**. You get a file that ends in `.mothball.zip`.
3. Open [Mothball](https://digital-naturalism-laboratories.github.io/mothball/), and drop the file on the page.

## The cut-out pictures

You don't have to export those. They are already on your computer, in `_processed`, in folders with the same names as your own. If you did the [Insert Exif](/docs/processing/process#exif) step, the time and location are inside them, ready for iNaturalist.

## A copy for a colleague

See [Work with Other People](/docs/processing/collaborate/).
