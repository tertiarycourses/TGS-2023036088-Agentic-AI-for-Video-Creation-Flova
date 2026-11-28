---
name: flova-video-create
description: "Use after the storyboard is APPROVED. Makes each shot in Flova: scene prompt rules, opening first to lock voices, previews before finals, fix only the broken shot."
---

# Flova video creation: from approved storyboard to a rough cut

## Where you are running
- **Flova's own Agent**: generate in the project; every result is saved per shot so the user can compare versions.
- **An outside agent** (Hermes, Claude Code) with the `flova` skill: send each request through that skill and read real progress, assets and export readiness through it. Never guess project state.

## Preconditions
- The storyboard is **APPROVED** (`flova-storyboard`). If not, stop: "Video starts after the storyboard is approved."
- The credit cost is shown and the user agrees before every generation round.

## 1. Scene prompt rules (every shot)
1. **Name everyone in the shot, then "and nobody else"**, or a stranger walks in. Mention each Element with `@`.
2. **One continuous shot, no cuts**, unless the shot is meant to be multi-shot.
3. **Exact lines**: `@Rachel says, spoken in English exactly as written: "Ah Ma… can I borrow some money?"`
4. **Where each person stands** and where they move (Rachel frame-left).
5. **A camera move** in most shots (a slow push, an arc). Static is a choice.
6. **The same voice description** for a character in every shot (pitch, pace, texture, accent described by how it sounds), pushed up or down only for the emotion.
7. **Silent tail**: every line ends 2-3 s before the shot ends, so shots join cleanly.
8. **The film look line**, word for word. **No on-screen text**: titles, rules and the disclaimer go on in the edit.

## 2. Lock the opening first
Generate the **opening scene (about the first 15-30 s)** before anything else. Review it with the user: look, acting, camera and **every voice**. A voice set wrong here carries into every later shot. Only then generate the rest.

## 3. Previews, then final renders
- Make each shot as a **preview** first (Flova's preview mode, or 720p). Fix framing, action and continuity while it is cheap.
- Make the **final render** (1080p) only for previews the user approves: same Elements, same prompt, same camera move.
- Continuity: start each shot from its approved storyboard image; for back-to-back shots in one room, use the previous shot as the reference so the action continues.

## 4. Fix only what is broken
When the user spots a fault ("shot 5: Rachel's glasses are missing", "the receptionist stops talking for no reason"):
1. Restate it as a change to that shot only; keep everything else word for word.
2. Show the cost, then regenerate **that shot only** (preview first). In Flova the user can also comment on the shot; change only what the comment asks.
3. Keep both versions; the user picks one.

## 5. Spend where it matters
The best model you can afford goes to Episode 1 and its hook. Later episodes may use a cheaper model with the same Elements and look, so the change is hard to notice.

## 6. Assemble and report
- Assemble the rough cut on a timeline in storyboard order. Export **v1 at 720p** for review.
- Report: shot list with status (preview / final / redo), credits spent against the budget, anything you could not verify. Then: "Next: the `flova-video-edit` skill finishes the cut on Flova or in LahLah Video."

## Never
- Generate before APPROVED and the user's yes on the cost.
- Regenerate the whole episode to fix one shot.
- Ask the model to draw captions, rules or the disclaimer.
- Use a real person's name, face or voice.

Method drawn from: Mira AI (Nov 2026), Higgsfield AI (Oct 2026), Roboverse (Oct-Nov 2026) and Andy Lo (Oct 2026) micro-drama tutorials on YouTube; Flova docs, "Previews and Final Renders".
