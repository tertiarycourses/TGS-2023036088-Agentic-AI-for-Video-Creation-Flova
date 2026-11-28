# Lab 03 — Create Episode 1 with the Flova Video Agent

**Course:** Agentic AI for Video Creation (TGS-2023036088)  
**Day 1 · Topic 2 · about 75 minutes · slides 85–91 · K2, A4 (preparation)**  
**Agent:** Flova (flova.ai) — an AI video agent, with the course's Flova skills  
**Features:** Four Flova skills · Elements as one-face sheets · Creative Brief · five story rules · storyboard images · previews, then finals · Timeline · export

## The story so far

Planning is done. Priya has opened a Flova account for the studio. Your job today: get a first cut of Episode 1 that follows your storyboard and keeps Rachel, Ah Ma and the tin consistent from shot to shot.

## Your goal

Direct a video agent through brief, storyboard, generation and assembly — confirming at each checkpoint instead of hoping.

## You'll produce

The Flova skills uploaded; Flova project "EP01 The Rainy-Day Tin" with four Elements, an approved storyboard and rough cut v1 exported

## What is in this folder

- `assets/flova-prompts.md`
- `assets/element-prompts.md`
- `assets/checkpoint-log-template.md`
- `prompts.md` / `prompts.pdf` — every prompt, ready to paste
- `evidence/checklist.md` — what to capture as proof

## Why each step matters

- Flova calls itself an all-in-one video agent: one chat that writes, storyboards, generates images, video, voice and music, and edits the timeline. You stay the director.
- A Flova Skill is a reusable workflow the Agent follows. The course ships four (flova-reference-sheets, flova-storyboard, flova-video-create, flova-video-edit); you upload the folders once and every project can use them. Hermes reads the same folders in Lab 5.
- Elements are Flova's reusable characters, places and props. The sheet rule keeps them consistent: plain grey, full body front with the face hidden, full body back, face close-up — one face, so the model never picks between two. Rooms are empty and three-quarter wide; props show every state.
- Pictures cost a fraction of video. Storyboard images from the Elements let you fix faces and framing before you pay for a shot; previews come before final renders for the same reason.
- The Creative Brief card asks for project name, video type, target audience, output language, aspect ratio, duration, narrative driver, visual style and sound tonality. These are the same decisions you made in Lab 1.
- Choose to pause at key checkpoints rather than run everything in one pass. A checkpoint costs you a minute; a wrong generation costs credits.
- Generation runs in parallel and uses credits by model, length and resolution. Export the first cut at 720p; you will export the final at 1080p in Lab 4.

## Step by step

1. **Sign in** — Go to flova.ai and sign up or sign in. Check your credits; use the trainer's team account if you are short.
2. **Upload the skills** — + → Skills → Upload local Skill file → Folder: upload each flova-* folder in ../skills. Enable them.
3. **Build the Elements** — Prompt A (flova-reference-sheets): Rachel, Ah Ma, the tin and the HDB living room. Approve each sheet.
4. **Brief and storyboard** — Prompt B (flova-storyboard): Creative Brief, five story rules, one image per shot; it pauses for you.
5. **Check the storyboard** — Compare it with yours; Prompt C corrects shots that differ. Check every face, then reply APPROVED.
6. **Opening first, previews** — Prompt D (flova-video-create): the opening to lock the voices, then previews; finals only for approved previews.
7. **Rough cut and export** — Let Flova assemble the rough cut. Export v1 at 720p. Log every checkpoint decision.

## The prompts

### PROMPT A — build the Elements (flova-reference-sheets)

> Use the flova-reference-sheets skill.
>
> Film look for every prompt: warm slice-of-life look, soft
> natural window light, kopi brown, cream and teal accents,
> gentle film grain, Singapore HDB interiors.
>
> Make Elements for @Rachel, @AhMa, @BlueTin and
> @HDB_living_room from the character bible (attached).
> Rachel: round tortoiseshell glasses, mustard-yellow cardigan.
> Ah Ma: jade bangle on the left wrist, floral blouse.
> Characters: grey sheets, three panels, one face. The room
> is empty, in a wide three-quarter view. The tin: closed, open,
> envelopes out, the dent close up. Show the credit cost first.

### PROMPT B — brief and storyboard (flova-storyboard)

> Use the flova-storyboard skill. Create Episode 1 of
> Kopi & Coins, "The Rainy-Day Tin": a 60-second vertical (9:16)
> money story for young working adults in Singapore, cast
> @Rachel, @AhMa and @BlueTin, set in @HDB_living_room.
>
> Follow my storyboard (attached): six shots - the dead laptop
> and the $1,400 quote, the video call with Ah Ma, the blue tin,
> three savings buckets on payday, six months later paying
> calmly for a cracked phone, and the end card. Check it against
> the five story rules, draw one image per shot, and pause for
> my approval before any video.

### PROMPT C — correct the storyboard

> Before generating, change the storyboard to match mine:
> - Shot 2 is a medium shot. Keep Rachel on the left of frame
>   and Ah Ma on the right for the whole call.
> - Shot 3 is a close-up insert of the tin. The lid opens to
>   show three envelopes labelled RAINY DAY, ANG PAO, HOLIDAY.
> - Shot 4 needs the on-screen text "Rule 1: rainy day first."
> Keep every other shot. Show me the revised storyboard.

### PROMPT D — opening first, then previews (flova-video-create)

> Use the flova-video-create skill. The storyboard is APPROVED.
>
> Make the opening (shots 1-2) first as previews and stop, so I
> can check the look and Rachel's and Ah Ma's voices. On my OK,
> preview the other shots. Narration in Rachel's voice, gentle
> piano music. No captions or text in the shots: they go on in
> the edit. Render finals only for the previews I approve, then
> assemble the rough cut and export v1 at 720p. Show the credit
> cost before each round.

## Check your work

- [ ] The four flova-* skills are uploaded and enabled.
- [ ] Rachel, Ah Ma, the blue tin and the HDB living room exist as Elements; each character sheet shows exactly one face.
- [ ] The Creative Brief is set to 9:16, 60 seconds and English.
- [ ] You paused at the storyboard checkpoint; the opening was previewed and the voices approved before the other shots.
- [ ] The storyboard matches your six shots (or you recorded why not).
- [ ] Rachel looks the same in every shot of the rough cut.
- [ ] v1 is exported and your checkpoint log is saved.

## If it goes wrong

- **Not enough credits** — Make a 30-second version with three shots, or use the trainer's team account.
- **A face changes between shots** — Reply in the chat: "Shot 4: regenerate using @Rachel exactly; keep everything else."
- **Generation is slow** — It runs in parallel and can take several minutes. Move on to the checkpoint log while it works; do not restart the job.

## Stretch

- Ask Flova to save your workflow as a Skill so Episode 2 can reuse the brief and style.

> **A video agent multiplies your decisions. Clear direction at the checkpoints is what turns credits into a usable cut.**

## Next

Lab 04 — Review and Refine the Edit. Keep what you produced — the next lab starts from it.

## Safety

Use only this lab's fictitious characters and data and your own accounts. Never paste an API key, password or personal data into a prompt, a file you share or a screenshot. Nothing is uploaded publicly; upload plans stay private until a person approves.
