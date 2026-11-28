# Courseware Changelog

## v5.2 - 28 November 2026 — Flova + Hermes edition

- Four Flova skills extracted from five micro-drama workflows on YouTube (Higgsfield AI, Andy Lo, Roboverse x2, Mira AI): `flova-reference-sheets`, `flova-storyboard`, `flova-video-create` and `flova-video-edit`. Markdown-only folders that upload to Flova (+ > Skills > Upload local Skill file > Folder) and load in Hermes (`~/.hermes/skills/`).
- Labs 3-5 updated: Lab 3 runs on the skills (Elements as one-face sheets, storyboard images, opening first, previews then finals); Lab 4 finishes the cut on Flova's timeline or in LahLah Video (`make_lahlah_edit.py`); Lab 5 loads the same skills into Hermes. New `labs/skills/`, `labs/instruction.pdf`, `labs/index.html`, the prompt link page `labs/prompts.html` and a `prompts.html` per lab.
- New slides: One Face per Sheet, Four Flova Skills, Five Story Rules, Finish on Flova or Hand Off to LahLah Video; the Hermes skills table adds the course skills. Deck 155 slides. Assessment papers unchanged.

## v5.1 - 9 November 2026 — Flova + Hermes edition

- Same design system as the Claude + Higgsfield edition (v6.2): big-number, video and Shorts layouts, the light download panel (Install Hermes Agent) and a "Login to LMS and Download Course Material" slide with the real TMS sign-in screenshot after the Ground Rules.
- Topic 1 adds the impact of AI on video creation (Owl & Co., Billboard, Business Insider figures) and five use cases (AI movie, micro-drama, singer, influencer, marketing video), with PLANET HELL and four YouTube Shorts playable in Slide Show.
- Topic 3 now ends with the core ethical issues of GenAI video: four verified figures (Arup deepfake, CISAC/PMP Strategy, MIT Technology Review, studio lawsuits against Midjourney) and seven studio rules (consent, copyright, deepfakes, jobs, bias, energy, labelling). The LG gives them their own section.
- The three topic recaps get their own titles; the Topic 3 recap adds "Accountable". Day 2 afternoon re-timed: the multi-agent lecture is 20 minutes, Lab 6 keeps its 50 minutes, ethics and summary run from 4:10 PM.
- The deck now opens in PowerPoint without the Repair prompt: broken template links relinked and `presentation.xml` in schema order, and the build fails if either fault returns. Deck 149 slides.
- Assessment papers unchanged.

## v5.0 - 8 October 2026

- Realigned to the approved Course Proposal and course page: three Learning Units (LU1-LU3) and Learning Outcomes LO1-LO3 verbatim; TSC Video Editing-4 (MED-MPN-4005-1.1) Knowledge K1-K5 and Abilities A1-A7 now stated on the slides (Learning Outcomes, K and A list slides, a per-topic LO/K/A slide) and in every document.
- Topics renamed to the published outline: Creative Strategy and End-to-End Video Production with Agentic AI; AI-Assisted Video Editing, Storytelling and Quality Assurance; Workflow Optimisation, Industry Compliance and Emerging Video Technologies.
- New content: history of AI; agentic AI vs AI agents; anatomy of a single AI agent; principles of video creation (story structure, script, storyboard, shot sizes, angles and movement, characters, composition, sound, captions); quality issues; edit types; editing standards (legal and broadcast); post-production work plans; the Flova video agent (Elements, Creative Brief, checkpoints, credits, micro-drama structure); story and technical review; parameters and solution types; Hermes Agent (install, skills, Skills Hub, plugins, MCP, profiles, SOUL.md, Kanban, cron); connecting Flova through its Agent CLI; industry standards; remedial action plans; emerging technologies and adoption.
- Six connected labs on one financial-planning micro-drama series (Kopi & Coins: "The Rainy-Day Tin", "Daniel's Bonus"), each with README, prompts, templates, samples and evidence checklist (MD + PDF).
- Deck redesigned (142 slides) on the design system shared with Agentic AI Applications with Codex; house admin slides reused; speaker notes carry the Learner Guide explanations.
- New Facilitator Guide and Assessment Plan; the AP annexes carry the WA and PP questions, model answers, minimum evidence and marking rubrics.
- Assessment v10 (supersedes the v9 papers on Drive dated 26 Sep 2026): WA 5 questions (K1-K5), PP 3 tasks (A1-A7 — A7 was unassessed in v6/v8); Competent / Not Yet Competent.
- v4.0 deck, documents, labs, build scripts and images archived locally.

Affected artifacts: PPT/PDF, LP, LG (DOCX/PDF/Markdown), FG, AP, assessments, labs, README.

## v4.0 - 16 September 2026

- Simplified the two-day course around practical video creation and removed low-level contracts, schemas, hashes, codecs and implementation metrics from the PPT.
- Rebuilt the visual deck to 129 slides across four topics, with four new photographic course visuals and more prompt, storyboard and before-after examples.
- Added practical prompt-engineering guidance covering audience, subject, action, setting, camera, style, format, continuity and focused revision.
- Consolidated eight technical labs into four connected creative labs: first video, tools and skills improvement, five-agent Kanban production, and one-minute micro-drama.
- Added Researcher, Scriptwriter, Video Creator, Auditor and YouTube Publisher profiles, private upload guidance and a paused publishing schedule.
- Added a series bible, character bible, six-shot storyboard, character-consistency prompts and episode-continuity review.
- Regenerated the PPT/PDF, Learner Guide DOCX/PDF/Markdown, Lesson Plan DOCX/PDF, lab Markdown/PDF resources and demonstration videos.
- Archived the v3.0 deck and lab package locally before publication.

Affected artifacts: PPT/PDF, Learner Guide DOCX/PDF/Markdown, Lesson Plan DOCX/PDF, Labs, README, slide map and practical slide inventory.

## v3.0 - 15 September 2026

- Replaced the active n8n workflow with Hermes Agent across the PPT, Learner Guide, Lesson Plan and eight Labs.
- Added official Hermes Desktop setup, MiniMax-M3 configuration, credential isolation and live trial/quota verification.
- Added the FRAME-CUT video prompt engineering framework and copy-ready prompts in Markdown/PDF.
- Added governed Remotion, Manim, Higgsfield and FFmpeg tool routing plus reusable Hermes video skills.
- Added custom brand, tone and style controls with a runnable branded-video skill and sample MP4 evidence.
- Added research, video, independent review and YouTube upload agent contracts, durable Kanban dependencies, human approval hashes and idempotency.
- Added private YouTube upload preparation and a paused Hermes cron publishing workflow.
- Rebuilt and visually reoriented the 200-slide deck with a new Hermes production-control cover image.
- Archived the v2.0 courseware and lab package locally before publication.

Affected artifacts: PPT/PDF, Learner Guide DOCX/PDF/Markdown, Lesson Plan DOCX/PDF, Labs, README, slide map and technical-anchor inventory.

## v2.0 - 29 August 2026

- Rebuilt the two-day course around an evidence-led n8n agentic-video workflow.
- Added eight connected labs, technical QA, human approval and controlled YouTube release evidence.
- Published the verified package to Drive, LMS-TMS and learner-safe GitHub.
