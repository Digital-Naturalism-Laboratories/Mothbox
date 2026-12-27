---
layout: default
title: 6. Work with Other People
parent: Refining Data
nav_order: 6
permalink: /docs/processing/collaborate/
---

# Work with Other People
{: .no_toc }

Do you have a friend who knows beetles? Send them your insects! They identify them on their own computer and send their work back, and Classify adds it to yours.

* TOC
{:toc}

## 1. Send your project
{: #send }

1. In [Classify](/docs/processing/classify), open your project.
2. Press **⋯** next to its name, and choose **Export zip for a collaborator**.
3. Tick the sessions you want to send, and press **Export zip**.

<img width="1400" height="414" alt="The menu of a project in Classify" src="/assets/images/refining/classify-menu.png" />

<img width="450" height="516" alt="The options for the zip" src="/assets/images/refining/classify-export-zip.png" />

The normal options are right for most people. The zip has the cut-out insects, all the identifications, your morphospecies, and your species list, but not the original photos.

| Option | When to change it |
|:--|:--|
| **Records only** | Switch it **on** to send your work *back*. No pictures, so it's small. |
| **Transparent background-removed patches** | Switch it off for a smaller zip |
| **Original full-size source images** | Switch it on only if they need the whole photos. The zip gets much bigger. |

As an example, our Tucson project has 5 nights and about 118,000 cut-out insects. Its records alone are a zip of about 20 MB. The pictures make it many times bigger, so for a whole season, use a hard drive or a file sharing service instead of email.

{: .note }
> The zip includes the locations of your deployments. Think about that if there are rare species in it, or if it's somebody's home.

You don't have to use a zip. You can also give somebody the whole `_processed` folder from your project. That's [the part with all the results](/docs/processing/projects/#processed).

## 2. What your friend does

1. Unzip it.
2. Open [classify.mothbox.org](https://classify.mothbox.org) in Chrome or Edge, and type **their own name**.
3. Choose the unzipped folder.
4. Identify insects!
5. When they are done: **⋯ > Export zip for a collaborator…**, switch on **Records only**, and send you that small zip.

They don't need Mothbot Process or your original photos.

{: .important }
> Don't process these nights again while somebody is working on them. Their identifications belong to the insects you sent.

## 3. Add their work to yours
{: #import }

1. Open **your** project, press **⋯**, and choose **Import a collaborator's changes**.
2. Choose the zip they sent you.
3. Look at the summary. Nothing has changed yet.
4. Press **Merge**.

<img width="600" height="481" alt="The summary before merging, with new identifications and disagreements" src="/assets/images/refining/classify-merge.png" />

**Nothing you did gets deleted.** Every name from both of you stays in each insect's [history](/docs/processing/classify#details). If you both named the same insect differently, you choose what to show:

* **Show the newer one, and tag them "Needs attention".** This is the normal choice. You can find them with the tag filter, and decide one by one.
* **Keep the identifications already here.**
* **Use their identifications.**

To go through the disagreements, filter by **Needs attention**. Select the ones that are right and press **A** to agree, or press **D** to change the name. Press **K** to mark them as checked without changing the name.

Changed your mind? You can undo the import. Classify also makes a backup first, in `_processed/_backups`. If you import the same zip twice by accident, nothing is added twice.

## Work with a bigger group

* **Give everybody their own nights**, or their own group of insects. That's faster than having everybody look at everything.
* **Keep one main copy** of the project, with one person who imports everybody's work.
* **Everybody uses their own name**, and always the same one.
* **Use the same species list.** It's in the zip already.
* **Agree on names for morphospecies.** If two people use the same name for something different, Classify tells you when you import.
