---
layout: default
title: 4. Species Lists and Field Sheets
parent: Refining Data
nav_order: 4
permalink: /docs/processing/species-lists/
---

# Species Lists and Field Sheets
{: .no_toc }

These two files are optional, but they make your data better. You make them once, and use them in both Process and Classify.

* TOC
{:toc}

## Species list
{: #species-list }

A species list is a table of the creatures that could be in your photos. Process only guesses names that are on it, and Classify uses it when you search for a name. With a list for Canada, nothing gets identified as an insect that only lives in Indonesia.

**You don't need to do anything to start.** A list of all the insects in the world, from [GBIF](https://doi.org/10.15468/dl.4j8kfb), is built in.

A list for your own region gives you fewer wrong guesses, and shorter lists to choose from.

### Make one for your region
{: #make-list }

It's free, but you need an account at GBIF.

1. Go to the [occurrence search on gbif.org](https://www.gbif.org/occurrence/search).
2. Choose what you want with the buttons at the top. In this example, that is the scientific name *Insecta*, in Panama and Costa Rica.

    <img width="700" height="284" alt="The filters on the GBIF website" src="/assets/images/refining/gbif-filters.png" />

3. Go to **Download**, and sign in.
4. Find **Species list**, and press **Configure**.

    <img width="700" height="326" alt="The Species list option on GBIF" src="/assets/images/refining/gbif-species-list.png" />

5. Leave the default, **Catalogue of Life**, and continue.

    <img width="700" height="232" alt="Choosing the Catalogue of Life" src="/assets/images/refining/gbif-taxonomy.png" />

6. Accept the terms, and start the download.
7. Wait for the email that it's ready. That usually takes less than 15 minutes, but it can be up to 3 hours. Then press **Download archive**, and unzip the file.

    <img width="700" height="294" alt="The finished download with its DOI" src="/assets/images/refining/gbif-download.png" />

8. Give it a name you will recognize, and put it in your project folder.

Your list has a **DOI**, a permanent link like `https://doi.org/10.15468/dl.x3qf72`, so other people can see exactly which list you used. Put it in the file name, like `PanamaCostaRicaInsect_10.15468.dl.x3qf72.csv`. If you don't, the programs look it up on the internet.

How broad should it be? It's up to you! All arthropods, all insects, or just one family of moths.

### Use it

* **In Process:** press **Browse** under **Species List** on the Setup tab.
* **In Classify:** open your project, and press **Change** next to **Taxa list**. It shows the lists it finds in your folders. If yours isn't there, press **Select other taxa list**.

<img width="1400" height="603" alt="Choosing a species list in Classify" src="/assets/images/refining/classify-species-list.png" />

We also keep [a few lists for different countries on GitHub](https://github.com/Digital-Naturalism-Laboratories/Mothbox/tree/main/AI).

## Field sheet
{: #field-sheet }

The field sheet has everything about your deployments that isn't in the photos: where they were, how high, who put them there, and what the place was like. In Process it's called the **metadata field sheet**.

{: .important }
> Fill it in for **every single deployment**, on the day you do it. Nobody remembers it three months later!

### Collect it

Use whatever works for your team:

* our [printable sheet](https://drive.google.com/file/d/1rVujqoBMaxdqsiW63DhljWCpULg9bjxY/view?usp=drive_link), to take to the field
* our [online form in English and Spanish](https://docs.google.com/forms/d/e/1FAIpQLSdgCwPrF7kEagmb3gvLT0CNaEj_S5SUKgE84Er7Go7YfueTxg/viewform?usp=sf_link), as an example to copy. Make your own copy of a form, so that the answers come to you.
* your own spreadsheet

If you only have a few deployments, you don't need a file. You can [type it into Process](/docs/processing/process#metadata).

### Make the file

Process reads a **CSV file** with one row for each deployment. You can save one from Excel, Google Sheets, or LibreOffice. Start from [our example](https://github.com/Digital-Naturalism-Laboratories/Mothbox/blob/main/AI/Mothbox_Main_Metadata_Field_Sheet_Example%20-%20Form%20responses%201.csv).

**The most important column is `deployment_name`.** It connects the row to your photos, so it must be the same as the name of the deployment's folder, or of a folder above it. For photos in `Tucson/DesertHouse/Cactus/superDorada_2026-08-11`, that is `Cactus`.

{: .note }
> In a big project, use longer folder names that can't be mixed up. We use the project, the site, the Mothbox, and the date it was deployed: `Tucson_Cactus_superDorada_2026-08-11`.

These are the other columns it knows. Fill in the ones you have:

| About | Columns |
|:--|:--|
| **Where** | `latitude`, `longitude`, `height_above_ground`, `site`, `site_description`, `habitat`, `land_use_type`, `facing_direction` |
| **When** | `deployment_date`, `collect_date`, `UTC`, `schedule` |
| **Who and why** | `crew`, `project`, `dataset`, `notes`, `data_storage_location`, `sheet` |
| **The device** | `device`, `device_type`, `firmware`, `sensor_type`, `sensor_resolution` |
| **The light** | `attractor`, `attractor_location`. For more lights: `attractor1` to `attractor5`, each with `_location`, `_power`, and `_settings` |
| **The target** | `target_type`, `target_width_cm`, `target_height_cm`, `target_distance_cm` |

You can add your own columns too, and they are saved with your data. Capital letters and spaces in the column names don't matter.

### Use it

In Process, press **Browse** under **metadata field sheet** on the **Setup** tab, before you start. The automatic run then doesn't have to stop and ask.
