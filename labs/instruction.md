# Instructions — Skills and Prompts

**Agentic AI for Video Creation (TGS-2023036088) · Flova + Hermes edition · v5.2**

Keep this page open during the labs: how to install the Flova skills, what each one does, and which prompt to run in each lab. Every prompt is also on `prompts.html` with a Copy button.

## 1. What is in this folder

| File | Open it to |
|---|---|
| `index.html` | start: Flova, LahLah Video, every lab |
| `prompts.html` | copy any prompt from any lab in one click |
| `skills/<name>/` and `skills/<name>.zip` | install the skills in Flova (Labs 3-4) and Hermes (Lab 5) |
| `lab-NN-…/README.pdf` | the full lab guide |
| `lab-NN-…/prompts.html` | one lab's prompts |

## 2. Install the skills

**In Flova (Lab 3).** In the input box on the home page or in a project, click **+** → **Skills** → **Upload local Skill file** → **Folder**, and pick one `skills/flova-…` folder (its root holds `SKILL.md`). Send; the Agent creates the Skill. Repeat for each folder, then open each Skill in **My** → **Creations** and turn on **Enable Skill**. In a chat, type `/` to pick a Skill by name.

**In Hermes (Lab 5).** Copy the `skills/flova-…` folders and `kopi-compliance-review` into `~/.hermes/skills/`, start a new chat, and run `hermes skills list`. Hermes drives Flova through the `flova` skill that Flova CLI installs.

**LahLah Video (optional, Lab 4).** A free CapCut-style editor. macOS: `curl -fsSL https://raw.githubusercontent.com/alfredang/LahLahVideo/main/install/install.sh | bash`. Windows PowerShell: `irm https://raw.githubusercontent.com/alfredang/LahLahVideo/main/install/install.ps1 | iex`.

## 3. The skills, in pipeline order

### 1. flova-reference-sheets  (Lab 3)

Use before any storyboard image or video in Flova. Builds each recurring character, place and prop once as an Element: one film look, grey one-face sheets, empty rooms, prop states.

**Call it:** "Use the flova-reference-sheets skill: Elements for @Rachel, @AhMa, @BlueTin and @HDB_living_room."

### 2. flova-storyboard  (Lab 3)

Use after Elements exist, before any video. Fills the Creative Brief, checks five story rules, one action per shot, a storyboard image per shot, then stops for approval.

**Call it:** "Use the flova-storyboard skill on my storyboard; pause for my approval."

### 3. flova-video-create  (Labs 3, 4)

Use after the storyboard is APPROVED. Makes each shot in Flova: scene prompt rules, opening first to lock voices, previews before finals, fix only the broken shot.

**Call it:** "Use the flova-video-create skill: the opening first, then previews."

### 4. flova-video-edit  (Lab 4)

Use to finish a cut on Flova's timeline or in LahLah Video (or CapCut): name cards, captions in the safe zone, music under voices, end card, -14 LUFS, measured QC.

**Call it:** "Use the flova-video-edit skill to finish EP01 v2. Route: Flova timeline or LahLah Video."

### 5. kopi-compliance-review  (Labs 5, 6)

Review a Kopi & Coins episode against the studio's editing standards and industry standards; report findings with evidence, risk and a remedial action. Use before any human approval or upload.

**Call it:** "/kopi-compliance-review Review Episode 1 v2."

## 4. Lab by lab: the prompts

### Lab 01 — Plan the Story with a Single AI Agent

ChatGPT (or Claude / Gemini) — one AI agent · about 50 minutes · K1, A1 · prompts page: `lab-01-plan-the-story-with-one-agent/prompts.html`

- PROMPT A — creative brief
- PROMPT B — the 60-second script
- PROMPT C — script review for edits
- PROMPT D — quality-issue forecast

### Lab 02 — Storyboard, Editing Standards and Work Plan

ChatGPT (same chat) + a spreadsheet · about 60 minutes · A2, A3 · prompts page: `lab-02-storyboard-standards-and-work-plan/prompts.html`

- PROMPT A — character bible
- PROMPT B — six-shot storyboard
- PROMPT C — editing standards and guidelines
- PROMPT D — post-production work plan

### Lab 03 — Create Episode 1 with the Flova Video Agent

Flova (flova.ai) — an AI video agent, with the course's Flova skills · about 75 minutes · K2, A4 (preparation) · prompts page: `lab-03-create-episode-1-in-flova/prompts.html`

- PROMPT A — build the Elements (flova-reference-sheets)
- PROMPT B — brief and storyboard (flova-storyboard)
- PROMPT C — correct the storyboard
- PROMPT D — opening first, then previews (flova-video-create)

### Lab 04 — Review and Refine the Edit

Flova (Storyboard, Timeline, chat) + LahLah Video (optional) + QC checklist · about 60 minutes · K2, K3, A4, A5 · prompts page: `lab-04-review-and-refine-the-edit/prompts.html`

- PROMPT A — targeted fixes in Flova
- PROMPT B — finish the cut (flova-video-edit)
- PROMPT C — ask the agent to check its work

### Lab 05 — Hermes, Flova, Skills and a Compliance Review

Hermes Agent (Desktop or CLI) + Flova CLI · about 60 minutes · K4, A6 · prompts page: `lab-05-hermes-flova-skills-and-compliance/prompts.html`

- COMMANDS — install Hermes (macOS / Linux / WSL2)
- PROMPT A — connect Flova (paste into Hermes)
- PROMPT B — run the compliance review

### Lab 06 — A Multi-Agent Video Studio on Kanban

Hermes (profiles, Kanban, dashboard, cron) + Flova skill · about 50 minutes · K5, A7 · prompts page: `lab-06-multi-agent-studio-on-kanban/prompts.html`

- COMMANDS — create the studio team
- PROMPT A — to the producer
- PROMPT B — the adoption plan

## 5. What the skills learned from working micro-drama makers

**Story.** Open on a question; make us care; let the viewer know more than the character; every beat turns with "but" or "therefore"; pay off, then open a bigger question.

**Elements.** One film look in every prompt. Character sheets on plain grey: full body front with the face hidden, full body back, face close-up — one face per sheet, one signature detail each. Rooms empty and three-quarter wide. Props in every state. If it appears twice, it gets a sheet.

**Storyboard.** One shot, one action, one line; a storyboard image per shot before any video, because pictures cost a fraction of video.

**Shots.** Name everyone, "and nobody else"; one continuous shot; the exact line, "spoken exactly as written"; where each person stands; the same voice every time; lines end 2-3 s before the shot. Make the opening first, preview before final renders, and fix only the broken shot.

**Edit.** Name cards the first time we meet someone; captions above the app buttons; music under the voices; about -14 LUFS; for a serial, freeze the last face in black and white.

## 6. Sources

- Higgsfield AI, "How We Made an AI Short Drama That Looks Like a Real Movie" (YouTube; search the title on YouTube)
- Andy Lo, "Micro Dramas Made $11B. Make One a Day With Claude" (YouTube; search the title on YouTube)
- Roboverse, "How to Make VIRAL Micro Dramas With AI (Full Workflow)" (YouTube; search the title on YouTube)
- Roboverse, "How to Start Making AI Micro Dramas Before 2027" (YouTube; search the title on YouTube)
- Mira AI, "The Only AI Micro Drama Tutorial You Need" (YouTube; search the title on YouTube)
- Flova docs: https://www.flova.ai/en/docs/features/skill/create-edit/
- LahLah Video: https://github.com/alfredang/LahLahVideo

## Safety

Use only this lab's fictitious characters and data and your own accounts. Never paste an API key, password or personal data into a prompt, a file you share or a screenshot. Nothing is uploaded publicly; upload plans stay private until a person approves.
