---
name: flova-reference-sheets
description: "Use before any storyboard image or video in Flova. Builds each recurring character, place and prop once as an Element: one film look, grey one-face sheets, empty rooms, prop states."
---

# Flova reference sheets: build every person, place and prop once

A video model forgets faces between shots. An Element is Flova's saved reference: once Rachel is an Element, every shot that mentions `@Rachel` uses the same face. **If it appears twice, it gets a sheet.** Pictures cost far fewer credits than video, so fix looks here, never in a clip.

## Where you are running
- **Flova's own Agent** (this Skill attached in a project, or enabled): create the Elements in the project and save them to the Asset Library.
- **An outside agent** (Hermes, Claude Code) with the `flova` skill from Flova CLI: do every Flova operation through that skill's commands, read the real project state through it, and never guess command syntax.

## Inputs (ask once, only for what is missing)
- The approved story brief or character bible (Kopi & Coins: `character-bible-template.md` or the studio brief).
- The episode's places and props.
- The credit limit for this step.

## 1. One film look
Write one look line and use it word for word in every sheet, storyboard image and shot. Kopi & Coins:
> warm slice-of-life look, soft natural window light, kopi brown, cream and teal accents, gentle film grain, Singapore HDB interiors

Save it in the project's `AGENTS.md` (Flova keeps it for every task in this project) or the project brief.

## 2. Character sheets
1. **Face first**: one realistic face close-up per character. Offer options; the user picks. Reject washed-out, "AI-smooth" faces.
2. **The sheet**, built from the approved face:
   - plain **mid-grey** background (not white, not black);
   - three panels: **full-body front**, **full-body back**, **face close-up**;
   - **the front panel shows no face** (head out of frame or turned away), so the sheet holds exactly **one face** and the video model never chooses between two;
   - one **signature detail** nobody else has (Rachel's round tortoiseshell glasses; Ah Ma's jade bangle on the left wrist).
3. **Small details** (jewellery, a watch): a separate close-up, used together with the sheet.
4. **Another look of the same person** (hair down, a flashback outfit): edit the approved sheet ("keep the face and build exactly; change only …"). Never start fresh. Save it as its own Element, e.g. `@Rachel_flashback`.
5. Save each approved sheet as an Element named for its handle: `@Rachel`, `@AhMa`, `@Daniel`.

## 3. Places
- **Empty of people**; people come from their own Elements.
- **Wide three-quarter view** that shows the layout: the door, the table, the window. A straight-on view makes the model guess the rest of the room when the angle changes.
- Rooms in the same building are made with the main room as the reference, so materials and light match.
- Save as Elements: `@HDB_living_room`, `@Rachel_desk_night`.

## 4. Props
- Six views: the angles **and the states** the story needs. The blue tin: closed, lid open, three envelopes out (RAINY DAY, ANG PAO, HOLIDAY), the dent on the lid's edge close up, in Ah Ma's hands for scale, on Rachel's desk.
- Invented logos only. Never a real brand.
- Save as an Element: `@BlueTin`.

## 5. Review: fix only what is wrong
1. Show every sheet. Check: one face, grey background, the signature detail, the right panels or states.
2. When something is off, say exactly what ("the bangle is on the right wrist; move it to the left; keep everything else") and regenerate **that sheet only**. In Flova you can also leave a comment on the Element; the Agent changes just that part.
3. The user approves each Element by name before any storyboard image or video uses it.

## Output
A table: handle, kind, signature detail, Element name, status (approved / redo). Then: "Elements approved. Next: the `flova-storyboard` skill."

## Never
- Put two faces on one character sheet, or any real person's face, name or likeness anywhere.
- Change an approved Element without saying so and saving it under a new name.
- Generate before the user agrees to the credit estimate.

Method drawn from: Higgsfield AI, Roboverse, Andy Lo and Mira AI micro-drama tutorials on YouTube (Oct-Nov 2026); Flova docs, "Create and Manage Skills" and "What Is Flova AI".
