---
layout: default
title: 8. Hacker Mode
parent: Refining Data
nav_order: 8
has_children: true
has_toc: false
permalink: /docs/processing/hacker/
---

# Hacker Mode
{: .no_toc }

All our software is open source. You can run it from the code, change it, use the parts in your own scripts, and train your own detector. This page is for people who are comfortable typing commands in a terminal. If you only want to process your photos, the [normal program](/docs/processing/process) does the same thing.

* TOC
{:toc}

## Run Process from the source
{: #source }

You need [Git](https://git-scm.com), `make`, and [Python](https://www.python.org/downloads/) 3.11 or newer.

```bash
git clone https://github.com/Digital-Naturalism-Laboratories/Mothbot_Process.git
cd Mothbot_Process
make setup
make run
```

It opens in your web browser, just like the normal program. `make run-watch` restarts it every time you change the code.

If you have a fast graphics card, do one of these after `make setup`:

| Graphics card | Command |
|:--|:--|
| NVIDIA (CUDA 11.8) | `make gpu-setup` |
| Intel | `make xpu-setup` |

**No `make`?** You can do the same by hand. On a Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ui.gradio_app
```

On Windows, the second line is `.venv\Scripts\activate`. If PowerShell refuses to run it, open PowerShell as Administrator once, and run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine`.

To update later, run `git pull`, and then the setup again.

{: .note }
> Older guides told you to use the scripts in the `AI/Mothbot` folder of the Mothbox repository. Those are old. The code is now in [Mothbot_Process](https://github.com/Digital-Naturalism-Laboratories/Mothbot_Process).

## What each script does
{: #scripts }

Every step is a script in the `pipeline` folder. In the order you run them:

| Script | What it does |
|:--|:--|
| `detect` | Finds the insects with our YOLO model, writes a `_botdetection.json` for each photo, and saves the cut-out patches |
| `cluster` | Compares the patches with DINOv2, and groups them with HDBSCAN |
| `identify` | Guesses what they are with BioCLIP, using your species list |
| `insert_metadata` | Adds your field sheet to the results |
| `insert_exif` | Writes the time and location into the patches |
| `pixel_mass` | Optional: removes the backgrounds with a better model, and measures the insects |

### From your own Python code

This is the best way to automate it, because you choose exactly which night to process. Save this in the `Mothbot_Process` folder, and run it from there:

```python
from pipeline import detect, cluster, identify, insert_metadata

if __name__ == "__main__":
    project = "/path/to/Tucson"
    night = project + "/DesertHouse/Cactus/superDorada_2026-08-11"

    detect.run(night, "trained_models/Anybug-Mixed-v2-0.pt", dataset_root=project)
    cluster.run(night, dataset_root=project)
    identify.run(night, "my_species_list.csv", dataset_root=project)
    insert_metadata.run(night, "my_field_sheet.csv", dataset_root=project)
```

`dataset_root` is the project folder. The results go to its `_processed` folder.

### From the terminal

Give every script the **project folder**. This processes the whole project, so for a big one, use the Python way.

```bash
python -m pipeline.detect --input_path /path/to/Tucson --yolo_model trained_models/Anybug-Mixed-v2-0.pt
python -m pipeline.cluster --input_path /path/to/Tucson
python -m pipeline.identify --input_path /path/to/Tucson --taxa_csv my_species_list.csv
```

Add `--help` to see all the options. Useful ones:

* `detect`: `--overwrite_prev_bot_detections 0` skips the photos that are already done.
* `identify`: `--device cpu` if your graphics card gives errors, and `--keep_all_taxa` to keep the insects that never come to light traps.

`insert_metadata` looks for one row in your field sheet that matches the folder you give it. So for a project with several deployments, use the program or the Python way.

{: .warning }
> Boxes drawn by a person, for example with [X-AnyLabeling](https://github.com/CVHub520/X-AnyLabeling), are never overwritten. The computer's own results are, so try your changes on a copy of your project first.

## Run Classify from the source
{: #classify }

Classify is made with TypeScript and React. You need [Bun](https://bun.sh).

```bash
git clone https://github.com/Digital-Naturalism-Laboratories/mothbot-classify.git
cd mothbot-classify
bun install
bun dev
```

Then open the address it prints, in Chrome or Edge.

## Read the data yourself
{: #data }

You don't need our software to use the results. In `_processed`:

* the `_botdetection.json` files have the outline, the guess, the cluster, and the metadata of every insect in a photo
* the files in `02_records` and `03_classifications` are [NDJSON](https://github.com/ndjson/ndjson-spec): one JSON record on each line
* the [Darwin Core CSV](/docs/processing/export/#darwin-core) is the easiest place to start

## Train your own detector

Our model works on insects on a white target. Do you photograph something else? You can [train your own](/docs/processing/process/hacker/trainingAI/).

## Help us!

Found a bug (the bad kind), or made something better? Open an issue or a pull request for [Process](https://github.com/Digital-Naturalism-Laboratories/Mothbot_Process), [Classify](https://github.com/Digital-Naturalism-Laboratories/mothbot-classify), or [the Mothbox](https://github.com/Digital-Naturalism-Laboratories/Mothbox).
