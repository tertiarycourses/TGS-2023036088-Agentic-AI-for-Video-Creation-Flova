---
name: flova-storyboard
description: "Use after Elements exist, before any video. Fills the Creative Brief, checks five story rules, one action per shot, a storyboard image per shot, then stops for approval."
---

# Flova storyboard: lock every shot as a picture before any video

Pictures cost a fraction of video. Every decision you can make on a storyboard image is a video credit you do not spend. Nothing is generated as video until the user approves the storyboard.

## Where you are running
- **Flova's own Agent**: work in the project's storyboard; the user can comment on any shot and you change only that shot.
- **An outside agent** (Hermes, Claude Code) with the `flova` skill: send the request to Flova through that skill, read the storyboard back through it, and never guess command syntax or project state.

## Preconditions
- Approved Elements for every recurring character, place and prop (`flova-reference-sheets`). Missing? Say so and offer to run it first.
- The approved script, or the story brief to write it from.

## 1. Creative Brief
Fill Flova's Creative Brief from the studio brief: project name, video type, target audience, output language, **aspect ratio 9:16**, **duration** (Kopi & Coins: 60 s), narrative driver, visual style (the film look line), sound tonality. Choose to **pause at key checkpoints**.

## 2. Check the story against five rules
Show a table, beat by beat: beat, rule, PASS or FAIL, fix. Rewrite **only** the beats that fail.

| # | Rule | Test |
|---|---|---|
| 1 | Question first | The opening raises a "why?" and holds the answer back. |
| 2 | Make us care | Early on, the hero is kind or fair and treated badly for it. |
| 3 | The viewer knows more | We see a danger or secret the character cannot. |
| 4 | Every beat turns | Beats link with "but" or "therefore", never "and then". |
| 5 | Payoff, then reopen | The win viewers hoped for, then a bigger question. |

For a series, also keep **show notes** in the project's documents: what happened, who knows what, who holds which prop. Read them before each episode; update them after.

## 3. The shot list
For each shot: ID (`S01-SH01`), time, shot size, angle, camera move, **one action**, the line (speaker in caps), on-screen text (added in the edit), sound, the Elements in shot (`@Rachel`, `@BlueTin`, `@HDB_living_room`), and a continuity line.
- **One shot, one action, one line.** Two story moments in one shot make the model invent its own cuts.
- Prefer fewer, longer shots where a conversation flows.
- Durations add up to the target length (±0.5 s).
- Faces in the upper third; text clear of the bottom 35% of a vertical frame.
- The 180-degree rule holds in two-person scenes (Rachel stays frame-left).

## 4. Storyboard images
1. Draw one image per shot, using the shot's Elements and the film look. Use the previous shot's image as a reference too, so people and props stay where they were.
2. The opening shot may get two or three images (wide, side, top-down) to fix the room.
3. Show them in shot order with the camera move, action and line beside each.
4. **Check every face against its Element**, and ask the user to check too. Regenerate only the images that fail, saying what was wrong.

## 5. The checkpoint
Send this and stop:
> **Storyboard v[N] is ready for review.** [K] shots, [X] s of [TARGET] s, [W] spoken words. Comment on any shot to change it, or reply **APPROVED** to start video.

Only an explicit approval counts ("approved", "go ahead", "yes, approved"). "Looks good, but…" is a change request: apply it, bump the version, ask again.

## Never
- Generate video before APPROVED.
- Change a shot the user did not ask to change.
- Put real people, real brands or real account screens in any shot.

Method drawn from: Andy Lo, "Micro Dramas Made $11B. Make One a Day With Claude" (YouTube, Oct 2026); Roboverse and Higgsfield AI micro-drama tutorials (Oct-Nov 2026); Flova docs, "What Is Flova AI".
