# Prompts — Lab 04: Review and Refine the Edit

Agent: Flova (Storyboard, Timeline, chat) + LahLah Video (optional) + QC checklist. Paste each prompt as written; change only what the lab tells you to.

## PROMPT A — targeted fixes in Flova

```
Make these three changes to the current cut and keep
everything else exactly as it is:

1. Shot 4 drags. Shorten it to 8 seconds and add a quick
   montage of three payday transfers.
2. The music is too loud under the narration. Duck the music
   by about 8 dB whenever Rachel speaks.
3. In shot 5 Rachel's glasses are missing. Regenerate shot 5
   only, using @Rachel exactly.

Then regenerate the auto captions, check every caption against
the narration, and show me the updated timeline.
```

## PROMPT B — finish the cut (flova-video-edit)

```
Use the flova-video-edit skill to finish EP01 v2.
Route: [Flova timeline | LahLah Video].

- Name cards the first time we meet Rachel ("Rachel Tan, 29")
  and Ah Ma ("Ah Ma, 74").
- Captions on every spoken line, two lines at most, above the
  bottom 35% of the frame.
- Music ducked under the narration; end card held 4 s with the
  call to action and the disclaimer.
- Export EP01_v2.mp4 at 1080x1920 and give me the QC table
  measured from the file.

LahLah Video: export the shots as S01-SH01.mp4 ..., run
make_lahlah_edit.py on the folder, open lahlah-edit.json.
```

## PROMPT C — ask the agent to check its work

```
Before I export, list for this cut: total duration, aspect
ratio, resolution, frame rate, whether captions are on every
spoken line, and any shot where a character's look differs
from their Element. Do not change anything — just report.
```
