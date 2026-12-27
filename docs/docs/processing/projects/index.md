---
layout: default
title: 1. What is a Project?
parent: Refining Data
nav_order: 1
permalink: /docs/processing/projects/
---

# What is a Project?
{: .no_toc }

**A project is a collection of data you want to work on and share.** On your computer it is just a folder with your photos in it. You decide what belongs together: one backyard, one field trip, or a whole year of monitoring in one forest.

* TOC
{:toc}

## The short version

1. Make a folder, and give it the name of your project, like `Tucson`.
2. Copy the night folders from your Mothbox into it.
3. Pick **that folder** in Process, and later in Classify.

That's enough to get started. The rest of this page helps when you have more than one Mothbox or more than one place.

## How your folders are read

```
Tucson/                              <- the project
    DesertHouse/                     <- your own organizing
        Cactus/                      <- a deployment
            superDorada_2026-08-11/  <- a session (one night)
            superDorada_2026-08-12/
        Ditch/                       <- another deployment
            superDorada_2026-08-13/
    _processed/                      <- the results (Process makes this)
```

* **A session is a folder with a date at the end of its name**, like `superDorada_2026-08-11` or just `2026-08-11`. The date must be written year-month-day, and the photos must be directly inside. Your Mothbox already names its folders this way.
* **A deployment is the folder that holds the sessions.** Name it after the place, so you know where it was.
* **Folders above that are up to you.** Sort by site, region, river, or year. You can have as many levels as you want, or none.

{: .important }
> If one Mothbox was in two places, make a folder for each place. Otherwise the nights from both places look like one deployment.

## Three examples to copy

**One Mothbox for one week.** Put the folder from the USB drive in your project:

```
MyBackyard/
    photos_backup_nastyMara/
        nastyMara_2026-12-27/
        nastyMara_2026-12-28/
```

**Many places.** Make one folder for each place:

```
CloudForest/
    RidgeTrail/
        boldRana_2026-03-01/
        boldRana_2026-03-02/
    River/
        OldBridge/
            nastyMara_2026-03-01/
        Waterfall/
            fuerteFrog_2026-03-01/
```

**Several projects.** Keep them side by side in one big folder. Every project gets its own results:

```
Mothbox Projects/
    MyBackyard/
        _processed/
    CloudForest/
        _processed/
```

Classify can open the big folder and show you all the projects in it.

{: .warning }
> The first time you use Process on new photos, pick the **project** folder (`CloudForest`), not the big folder around it. If you pick the big folder before anything in it is processed, everything inside becomes one single project.

## The `_processed` folder
{: #processed }

Process makes a folder called `_processed` in your project, and puts all the results there: the cut-out insects, the guesses, and everything you do in Classify. Your original photos are never changed.

It is much smaller than your photos, so it is **the part you share**. Somebody else can open it in Classify without your original photos. The easiest way to send it is [a zip from Classify](/docs/processing/collaborate/).

| In `_processed` | What it is |
|:--|:--|
| Folders with the same names as yours | The cut-out insects, and what was found in each photo |
| `02_records` | The list of everything in the project |
| `03_classifications` | **Every identification made by a person**, in one file for each person |
| `04_exports` | The files you export |
| `_specieslists`, `_backups` | Species lists you picked in Classify, and automatic backups |

Don't edit or rename things in there by hand. Do back it up: your photos can be processed again, but your identifications can't.

## Folders without a date

If a folder with photos has no date at the end of its name, Process leaves it out and tells you so.

* **The easy way:** in Process, press **Use as session folder** next to it.
* **The other way:** rename the folder so it ends in a date, like `FenceYard_2026-05-14`. Do this *before* you process it.

<img width="1400" height="651" alt="The list of folders in Process, with a folder that has no date and the button to use it anyway" src="/assets/images/refining/process-several-projects.png" />

The opposite also works: if Process treats a folder as a session and it isn't one, press **Not a session**.

## Moving, splitting, and merging
{: #move }

You might notice later that a deployment belongs in another project, or that one project should be two.

{: .important }
> Once a project is processed, don't move its folders around in Finder or File Explorer. Your identifications can lose the photos they belong to.

Do it in Process instead. On the **Setup** tab, open **Move a deployment to another project** or **Merge or split projects**. They move the photos, the results, and the identifications together. These two boxes show up once you have a processed project.

## Opening an old project

Did you process your data with an older version? Open it the same way. Classify updates it the first time, which can take a few minutes for a big one, and makes a backup in `_processed/_backups` first.

## File names
{: #file-names }

You never have to name a photo yourself. The Mothbox puts its own name, the date, the time, and the time zone in the name of every photo:

```
superDorada_2026-08-05T04-29-21-04-00.jpg
└ Mothbox ┘ └  date  ┘ └ time ┘└zone┘     (4:29 in the morning, UTC-4)
```

In the results, a file with the same name that ends in `_botdetection.json` has what the computer found in that photo. A file with exactly the same name that ends in `.json` was made by a person, for example with [X-AnyLabeling](https://github.com/CVHub520/X-AnyLabeling), and Process never overwrites those.
