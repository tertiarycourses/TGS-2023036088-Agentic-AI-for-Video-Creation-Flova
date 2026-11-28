# Agentic AI for Video Creation

Plan, make and scale short-form video with AI agents. Learners plan a micro-drama with a single AI agent, produce and refine it with the Flova video agent, and then run a studio pipeline with a team of Hermes agents. The whole course follows one story about money planning.

| Course detail | Information |
|---|---|
| Course code | `TGS-2023036088` |
| Programme | WSQ |
| TSC | Video Editing-4 (`MED-MPN-4005-1.1`), Skills Framework for Media |
| Duration | 2 days, 16 hours (14 training hours + 2 assessment hours) |
| Class time | 9:30 AM – 6:30 PM |
| Version | v5.2, Flova + Hermes edition, 28 November 2026 |
| Other editions | v7.0, Meta Muse — [TGS-2023036088-Agentic-AI-for-Video-Creation-Muse](https://github.com/tertiarycourses/TGS-2023036088-Agentic-AI-for-Video-Creation-Muse); v6.3, Claude + Higgsfield — [TGS-2023036088-Agentic-AI-for-Video-Creation-Higgsfield](https://github.com/tertiarycourses/TGS-2023036088-Agentic-AI-for-Video-Creation-Higgsfield) |
| Registration | [View course details and register](https://www.tertiarycourses.com.sg/wsq-agentic-ai-for-video-creation.html) |
| Funding | Up to 70% SkillsFuture funding for eligible Singapore Citizens and PRs (50% baseline; 70% for SMEs and learners aged 40 and above). Eligibility and terms apply. |

## About the course

This WSQ course is mapped to the Video Editing TSC. It teaches media professionals, content creators and marketers to plan, produce, review and scale short-form video with agentic AI. Learners use three kinds of agent: a single chat agent to plan the video, the Flova video agent to make and refine it, and a team of Hermes agents to run a repeatable, compliant pipeline.

## Learning outcomes

- **LO1:** Develop editing strategies and work plans to achieve creative vision.
- **LO2:** Assess edited footage to enhance storytelling and ensure technical compliance.
- **LO3:** Develop remedial actions to ensure industry compliance and facilitate the adoption of new technologies in visual editing.

## Topics covered

1. **Creative Strategy and End-to-End Video Production with Agentic AI** covers:
   - a short history of AI, and agentic AI vs AI agents
   - a single AI agent
   - principles of video creation: story, script, storyboard, characters, shots, sound and captions
   - quality issues, editing standards and work plans
2. **AI-Assisted Video Editing, Storytelling and Quality Assurance** covers:
   - the Flova video agent: Elements, the Creative Brief and checkpoints
   - reviewing footage for story and emotion
   - technical parameters, and how to fix quality issues
3. **Workflow Optimisation, Industry Compliance and Emerging Video Technologies** covers:
   - Hermes Agent, skills and plugins, and connecting Flova
   - industry standards and remedial actions
   - a multi-agent studio on Kanban, and adopting new technologies

## Labs: one studio, one story

Start at the live labs page, [tertiarycourses.github.io/…/labs/](https://tertiarycourses.github.io/TGS-2023036088-Agentic-AI-for-Video-Creation-Flova/labs/index.html), or every prompt in one click at [labs/prompts.html](https://tertiarycourses.github.io/TGS-2023036088-Agentic-AI-for-Video-Creation-Flova/labs/prompts.html) (the same files are in [`labs/`](labs/index.html)). [`labs/instruction.pdf`](labs/instruction.pdf) shows how to install the skills and lists every lab's prompts; [`labs/prompts.html`](labs/prompts.html) copies any prompt in one click. [`labs/skills/`](labs/skills) holds four Flova skills (flova-reference-sheets, flova-storyboard, flova-video-create, flova-video-edit) and the compliance skill. Each is a folder with `SKILL.md`, upload-ready in Flova (**+ → Skills → Upload local Skill file → Folder**) and in Hermes (`~/.hermes/skills/`). The method comes from five working micro-drama tutorials: one face per Element sheet, a storyboard image per shot before any video, the opening first to lock the voices, and fixing only the broken shot. Finish the cut on Flova's timeline or in [LahLah Video](https://github.com/alfredang/LahLahVideo).

Kopi & Coins is a fictitious Singapore studio that makes 60-second money stories. Episode 1 is *The Rainy-Day Tin*; Episode 2 is *Daniel's Bonus*.

| Lab | Agent | K & A |
|---|---|---|
| [01 · Plan the Story with a Single AI Agent](labs/lab-01-plan-the-story-with-one-agent/README.md) | ChatGPT, Claude or Gemini | K1, A1 |
| [02 · Storyboard, Editing Standards and Work Plan](labs/lab-02-storyboard-standards-and-work-plan/README.md) | ChatGPT + spreadsheet | A2, A3 |
| [03 · Create Episode 1 with the Flova Video Agent](labs/lab-03-create-episode-1-in-flova/README.md) | Flova + the flova-reference-sheets, flova-storyboard and flova-video-create skills | K2, A4 |
| [04 · Review and Refine the Edit](labs/lab-04-review-and-refine-the-edit/README.md) | Flova + the flova-video-edit skill; LahLah Video optional | K2, K3, A4, A5 |
| [05 · Hermes, Flova, Skills and a Compliance Review](labs/lab-05-hermes-flova-skills-and-compliance/README.md) | Hermes Agent + Flova CLI | K4, A6 |
| [06 · A Multi-Agent Video Studio on Kanban](labs/lab-06-multi-agent-studio-on-kanban/README.md) | Hermes profiles + Kanban | K5, A7 |

Each lab folder contains:
- a README (Markdown and PDF)
- copy-ready prompts
- templates and sample outputs
- an evidence checklist

## Courseware

- [Slide deck (PPTX)](courseware/PPT-Agentic%20AI%20for%20Video%20Creation-v5.2.pptx) · [PDF](courseware/PPT-Agentic%20AI%20for%20Video%20Creation-v5.2.pdf)
- [Learner Guide (DOCX)](courseware/LG-Agentic%20AI%20for%20Video%20Creation.docx) · [PDF](courseware/LG-Agentic%20AI%20for%20Video%20Creation.pdf) · [Markdown](LG-Agentic%20AI%20for%20Video%20Creation.md)
- [Lesson Plan (DOCX)](courseware/LP-Agentic%20AI%20for%20Video%20Creation.docx) · [PDF](courseware/LP-Agentic%20AI%20for%20Video%20Creation.pdf)

## Assessment

The assessment is held on Day 2 from 4:30 to 6:30 PM:
- **Written Assessment (SAQ):** 5 questions on K1–K5, 1 hour
- **Practical Performance:** 3 tasks on A1–A7, 1 hour

Both are open book. Results are recorded as Competent or Not Yet Competent.

## Public package boundary

This repository is for learners and contains:
- the slide deck
- the Learner Guide, including its Markdown version
- the Lesson Plan
- the lab pack

The following are kept private and are not published here:
- assessment papers and answer keys
- the Facilitator Guide and the Assessment Plan
- source references
- build tooling
- archives
- credentials

## Provider

Tertiary Infotech Academy Pte Ltd, UEN 201200696W.
