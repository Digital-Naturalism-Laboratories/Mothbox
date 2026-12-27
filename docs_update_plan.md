# Plan: update "Using Mothbox" and "Refining Data"

Drafted 27 Dec 2026. This file is outside `docs/`, so it is never published.

## Where this is

**Done (27 Dec 2026):**
- The old docs are frozen at `docs/archive/v5/` (mothbox.org/archive/v5/). `tools/archive_docs.py` makes the next one
- Part 1, *Using Mothbox*, is written for firmware 6.2.2. The old addresses redirect to the new pages

**Decided:** one guide for Pro and DIY; written for 6.2.2; images are in the Drive folder `1o3aGB1M...`; updating is by rsync from a computer (no update script for now).

**Done:** Part 2, *Refining Data* (Dec 27, 2026), for Process 1.1.42 and the Classify `dev` branch. The old addresses still work and go to the new pages.

**Before you publish:**
- ~~Merge firmware 6.2.2 to `main`, and put its image in the Drive folder~~ done
- Release Classify `dev` to `main`: the pages describe "Mark checked" (K) and the three choices for disagreements when you import
- ~~Fix the Classify bug where clicking a cluster label also selects insects from older detection runs~~ done on `dev`

**Never delete or rename pictures in `docs/assets/images`**: the frozen docs use them.

---

# Part 1: Using Mothbox

## What is wrong in the current pages

| Page | It says | Now |
|---|---|---|
| Configure Settings | Pick the Pro or the DIY image | One image runs both |
| Configure Settings | Edit the CSV in a text editor | Use the web app, or the settings editor page on the SD card |
| Configure Settings | The wifi settings "currently don't do anything" | They work: the box joins that network |
| Configure Settings, Useful Software | Hotspot `mothboxwifi`, password `lunaluna` | Open hotspot `mothbox-<box name>`, page at `http://10.0.0.1` |
| Configure Settings | Set the clock by editing `manualTime`, or with a phone hotspot named DINALAB | One button on the web app's Clock page |
| Configure Settings | Clone cards by following the v4.0 guide | `imaging/clone_shrink_sd.py` in the firmware repo |
| Modes | HI POWER is "not implemented yet" | Works, with cloud upload |
| Modes | Party mode = C1 + Active | C1 + Debug + Active |
| Both usage guides | Default schedule 19-20, 22-23, 1-2, 4-5 | 19, 21, 23, 2 and 4 o'clock, 60 minutes each, a photo every 2 minutes |
| Usage Guide (Pro) | Disarm with jumper wires when you collect it | Switch Active off |
| Both usage guides | Hold the white button 10 s to turn it off "gently" | That cuts the power. Use Shut down in the web app |

## New pages, in the order people need them

**Using Mothbox (landing page).** "Is this your first time? Start at 1." A row of links by task, and the "test at home first" warning (it is now repeated on three pages).

**1. First boot**
- Charge the battery first (this prevents the brown-out and bootloader problem)
- Download the image and flash it with Raspberry Pi Imager; answer No to OS customisation
- If the Pi won't start: the bootloader reset card
- Switch on Active and Debug, then power on
- What you should see: the "unpacking disk" screen for about 5 minutes, then the Debug screen with QR codes

**2. Set it up with your phone**
- Connect: scan the codes, or join `mothbox-<name>` (airplane mode on, wifi on), or use `mothbox.local` on a wifi it knows
- The four things to do every time: time zone and schedule, clock, light test, test photo
- Shut down from the web app
- **Switch Debug off before you deploy**
- No phone? The same settings editor, straight from the SD card

**3. Deploy in the field**
- A one-screen checklist, then the detailed steps with the existing photos and video
- Check it is ready: two quick blinks = good, eight slow blinks = camera problem, and what the Standby screen shows
- Field sheet, with a "you will need this later in Process" note
- UV safety

**4. Collect, charge and copy the data**
- Collect, switch Active off, look for damage and water
- Charging: right charger, red to green, 12 V vs 24 V, no parallel charging
- Copying photos: from the USB stick (`photos_backup_<box name>`), from the SD card, or from the web app's Photos page for a few
- Put them in a project folder, back up twice, then clear the USB
- Links straight into Refining Data

**5. Modes, switches, lights and screens (reference)**
- Table: mode, switches, what it does, is wifi on, does it sleep
- Every switch on the Pro board, with a labelled photo
- Setting the schedule by hand: U1 on, then the hour and day switches (each hour runs 59 minutes)
- DIY jumpers: P27 to GND = Off, P26 to GND = Debug
- What each blink means, and a gallery of the e-ink screens and alerts

**6. All the settings (advanced)**
- *Mothbox settings:* each section of the editor in the same order: time and place, schedule, device, wifi, HI POWER, cloud upload, identity (name, GPS, coin cell), web app and PIN
- *Camera settings:* focus and calibration, exposure, pseudo-global shutter, file type, HDR
- *HI POWER and cloud upload:* its own page, for permanent stations. Includes the warning that passwords on the SD card are readable

**7. Hacker mode**
- SSH in (Debug or HI POWER), and VNC for a desktop (Debug only), with `pi` / `luna`
- Update the firmware: rsync from a computer, and from GitHub (decision 4)
- What lives where on the box: scripts, photos, logs, settings, state
- Running scripts by hand, reading the logs
- Copying lots of photos over wifi
- Cloning one box to many

**8. Troubleshooting.** Keep, and add: can't find the hotspot (it stays off while a known wifi is in range), the page won't load on Android, CLOCK LOST and coin cell alerts, PHOTOS STOPPED, SCHEDULE ERROR, forgotten PIN.

**Goes away:** *Useful Software* (each tool moves to the step that needs it, logins to page 7), and one of the two usage guides if you agree to merge them.

## Pictures

- **I can make:** web app and settings editor screenshots, and every e-ink screen
- **Only you can take:** the switch block on a current Pro board with Active, Debug, U1, C1 and HI visible; a box in Debug next to a phone scanning it; the charger; the USB stick
- **Also out of date:** the printed Quick Reference Guide (English and Spanish) that goes inside each box

---

# Part 2: Refining Data

## What is wrong in the current pages

| Page | It says | Now |
|---|---|---|
| Organizing Data | A project is a "collection of datasets" with DatasetA, DatasetB | A project is the folder you pick, and it holds `_processed` |
| Organizing Data | Folders must be named `PROJECT_SITE_DEVICE_DATE` | Name them however you like; only the session folder's date matters |
| Organizing Data | Nightly folders are named `YYYY-MM-DD` | `<box name>_YYYY-MM-DD`, called session folders |
| Standard Processing | "Pick a datasets folder", with old screenshots | Pick a project, with a folder tree to choose sessions |
| Standard Processing | Has a second tutorial and Classify tips inside it | Each gets its own place |
| Classification | Nothing on sharing, importing, tags, devices or ID history | All are live |
| Hacker Mode | Open the `AI` folder of the Mothbox repo | The code moved to the Mothbot_Process repo |
| Home page | YOLO v8 and FiftyOne | Our Anybug model, and Classify |

## New pages

**Refining Data (landing page).** One picture: photos → Process → Classify → export or share. A five-word glossary: project, deployment, session, capture window, detection. Links to the ontology for the full definitions.

**1. What is a project? (organizing your folders)**
- **A project is a collection of data you want to work on and share.** On your computer it is the folder you choose in Process, and it gets a `_processed` folder
- How folders are read:
  - *Session folder:* its name ends in a date, with no dated folder inside it. Usually one night
  - *Deployment:* the folder that holds session folders
  - *Anything above that:* your own organizing (regions, streams); ignored by the software
- Three examples to copy: one box for one week; many sites; several projects side by side
- What is in `_processed`, why it is the part you share, and not to edit it by hand
- Folders without dates: mark them as session folders in Process
- Splitting, merging and moving: do it in Process, not in Finder or Explorer, or your IDs can lose their photos
- Opening an old project: it may take a few minutes to update, and it makes a backup first

**2. Quick start: from USB stick to your first bugs.** One night, start to finish, on one page. Based on the CIID crew's tutorial, credited to them.

**3. Process**
- Install (Windows, Windows CUDA, Mac, Linux), including the Mac "Open Anyway" step
- Setup: pick the project, tick the sessions, choose a species list and field sheet
- Run everything, or step by step: Detect, Cluster, ID, Metadata, Exif, Pixel Mass
- Adding new nights later, and re-running with a newer model
- Something wrong? Export a mini-dataset and send it to us

**4. Species lists and field sheets.** Pulled out of Organizing Data, because both programs use them. Notes that a worldwide insect list is built in, so this is optional.

**5. Classify**
- Open the project in Chrome or Edge, set your name, choose a species list
- Review: agree, identify, mark as error, with a table of all the hotkeys
- Layout: clusters, size, blurriness
- Morphospecies, tags, ID history, devices
- Getting new sessions to show up. **Never reset a project for this: it erases human IDs**

**6. Work with other people**
- Export a zip for a collaborator: which options, and how big each one gets
- What they do, and how they send back records only
- Import and merge: nothing of yours is replaced, disagreements are flagged, and there is an Undo
- Sharing with Antenna: only once we agree on the steps to publish

**7. Export:** Darwin Core CSV, visualizations, Mothball levels.

**8. Hacker mode.** The eight pages become three: run Process from source, what each script does, and train your own detector. The five step-by-step pages repeat the main tutorial with older screenshots.

## Pictures

I can make all of these from a copy of one of your real projects. They are from Tucson, and any project in "MB Projects" is OK to show.

---

# Order of work

1. ~~Freeze the current docs~~ done
2. Release 6.2.2: merge it to `main` in Mothbox_Firmware and put the image in the Drive folder, then publish these pages
3. ~~*Using Mothbox*~~ done
4. ~~*What is a project?* and the quick start~~ done
5. ~~The rest of Refining Data, and the home page~~ done
6. The printed Quick Reference Guide (English and Spanish): dropped for now
