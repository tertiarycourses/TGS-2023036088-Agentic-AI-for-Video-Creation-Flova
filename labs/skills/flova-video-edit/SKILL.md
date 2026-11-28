---
name: flova-video-edit
description: "Use to finish a cut on Flova's timeline or in LahLah Video (or CapCut): name cards, captions in the safe zone, music under voices, end card, -14 LUFS, measured QC."
---

# Flova video edit: finish the cut, on Flova or in LahLah Video

## Pick the route (ask once if the user has not said)

| Route | Use when |
|---|---|
| **A. Entirely on Flova** (default) | The cut needs trims, captions, music levels and text: Flova's timeline does all of it. |
| **B. LahLah Video** | The user wants a CapCut-style desktop editor, voice commands ("split here"), or Claude to drive the edit through LahLah Video's connector. |
| **C. CapCut** | The user already works in CapCut: Flova exports a CapCut editing draft with its media. |

## The edit recipe (every route)
1. **Order and trims** follow the approved storyboard. Hard cuts by default.
2. **Name cards**: each character's name and one short line the **first time** we meet them, about 2 s, upper third.
3. **Captions** on every spoken line: two lines at most, above the bottom 35% of the frame, clear of the right-side buttons. Check names and numbers by hand.
4. **On-screen text** (the rule of the day, numbers, the end card) is added here, never generated in the shot.
5. **Flashback**: a softer or desaturated look and a short white flash in and out.
6. **Ending**: for a serial, freeze the last face and drain the colour for 1.5-2.5 s, one moment before the answer. For Kopi & Coins Ep 1, the end card holds at least 3 s: "Start your rainy-day tin this payday." and "For general education only. Not financial advice."
7. **Sound**: dialogue first; music ducked about 8-12 dB under speech; licensed music only (record the licence).
8. **File**: 1080×1920, 9:16, constant frame rate, H.264 MP4, about -14 LUFS integrated, true peak no higher than -1 dBTP.

## Route A: entirely on Flova
- Use the project's **timeline**: re-order, trim, adjust each track's volume, add text and captions. Keep a separate timeline per version (`EP01 v1`, `EP01 v2`) so versions never overwrite each other.
- Ask the Agent for changes in words and name what stays: "Shorten shot 4 to 8 seconds; keep everything else."
- Export the final video at **1080p**.

## Route B: LahLah Video
1. From Flova, **export the project files** (or the CapCut draft ZIP) so you have each shot as an MP4. Save them in shot order as `S01-SH01.mp4`, `S01-SH02.mp4`… in one folder.
2. Write `lahlah-edit.json` in that folder (schema `lahlah-edit/1`): one clip per shot, `src` the local file name, `duration` and `trim_in`/`trim_out` from the storyboard timings, `transition_in` (cut by default), `caption` for on-screen text (the end card carries the disclaimer), `captions` with timeline seconds, `audio` for music (`"type": "music"`, volume about 0.3), `fps` = the shots' real frame rate (check with `ffprobe`). The lab's `make_lahlah_edit.py` builds it from the folder.
3. Open it: **File > Open edit…** in LahLah Video, or, if your tool list has LahLah Video's `open_handoff`, call it with the file's path. Edit with `run_command` ("add crossfade", "trim end to 4 seconds"), check frames with `snapshot`, export with `export` (preset `tiktok`).
4. No LahLah Video? Install it with: `curl -fsSL https://raw.githubusercontent.com/alfredang/LahLahVideo/main/install/install.sh | bash` (macOS) or `irm https://raw.githubusercontent.com/alfredang/LahLahVideo/main/install/install.ps1 | iex` (Windows PowerShell). Show each command before running it.

## Route C: CapCut
Export Flova's **CapCut editing draft**, open it in CapCut desktop, and apply the same recipe.

## Fix only what is broken
Name the fault and its second. Choose the cheapest fix: trim or re-order, then audio, then text; regenerate a shot last, and only that shot (`flova-video-create`, preview first).

## Report (always)
A QC table measured from the exported file (resolution, frame rate, duration, loudness, true peak, captions, end card), with PASS or FAIL against the studio's targets. Then the file name (`EP01_v2.mp4`), what changed, and: "Next: the compliance review."

## Never
- Report a value you did not measure.
- Use music without a licence, or real people, brands or account screens.
- Publish anything. Uploads stay private until a person approves.

Method drawn from: Andy Lo (Oct 2026) and Roboverse (Oct-Nov 2026) micro-drama tutorials on YouTube; Flova docs, "Export" and "Import into CapCut"; LahLah Video README (github.com/alfredang/LahLahVideo).
