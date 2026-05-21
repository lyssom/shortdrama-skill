---
name: shortdrama-skill
description: "This skill should be used when the user wants to create a complete short drama project end-to-end — from script to final video files. Orchestrates produce-anime, generate-media, and submit-anime-project as a unified pipeline. Keywords: short drama, end-to-end, full pipeline, MiniMax, Hailuo."
---

# Short Drama End-to-End Production (shortdrama)

## Overview

Unified orchestrator for short drama production: script → media → submission. Delegates to existing skills for each phase while tracking overall project state.

## Type

Hybrid (Builder + Automation + Orchestrator)

## Workflow

```
Phase 1 (Builder)  →  Phase 2 (Automation)  →  Phase 3 (Automation)
produce-anime          generate-media           submit-anime-project
   (script)               (images/video)             (batch submit)
```

## Required Clarifications

1. **Project name**: What is this project called?
2. **Genre/theme**: What type of story? (e.g., sci-fi, romance, mystery, cyberpunk)
3. **Visual style**: Which style from `visual_styles.json`? (select by name, ID, or Chinese name)

## Optional Clarifications

1. **Target audience**: Youth, all ages, etc.?
2. **Specific plot elements**: Any key plot points, themes, or settings to include?

## Before Implementation

Gather context to ensure successful execution:

| Source | Gather |
|--------|--------|
| **Codebase** | Check `projects/index.json` for current project numbering; check `.config/visual_styles.json` for available styles |
| **Conversation** | User's genre, visual style, character count |
| **Existing skills** | Read `../produce-anime/SKILL.md` for Phase 1 details |

## Execution Flow

### Step 1 — Initialize Project

Read `projects/index.json`, assign next `DM-XXX` number, create project directory.

### Step 2 — Execute Phase 1 (Script)

Run the `produce-anime` skill execution flow:
1. Write `metadata.json` with visual style
2. Generate `script/full_script.md` with 25-episode story arc
3. Generate `characters/character_bible.md`
4. Generate `scenes/scene_bible.md`
5. Generate `props/prop_bible.md`
6. For EP01-EP25: generate `dialogue.md` and `storyboard_config.json`
7. Generate `video_index.json`, update `projects/index.json`

### Step 3 — Confirm Phase 1 Output

Before proceeding to Phase 2, verify:
- [ ] All 25 episode directories exist (EP01-EP25)
- [ ] Each has `storyboard_config.json` and `dialogue.md`
- [ ] `video_index.json` exists
- [ ] User confirms script/structure is correct

### Step 4 — Execute Phase 2 (Media Generation)

Run `generate-media` skill:
1. Load `metadata.json` to get visual style `prompt_suffix`
2. Generate character reference images (3 per character)
3. Generate scene 4-grid images
4. Generate prop 3-view images
5. Generate 9-grid storyboard images per episode/segment
6. Generate videos (if not `--images-only`)
7. Generate `media_index.json`

**Note**: Ask user for confirmation before starting video generation (Phase 3 of media - longest phase).

### Step 5 — Confirm Media Output

Before Phase 3, verify:
- [ ] All reference images exist
- [ ] All storyboard images exist
- [ ] User reviews sample video if available

### Step 6 — Execute Phase 3 (Submission)

Run `submit-anime-project` skill:
1. Verify all `*_storyboard.png` files exist
2. Submit video tasks via MiniMax Hailuo 02
3. Poll for completion
4. Download videos
5. Generate `submission_report.json`

### Step 7 — Final Report

Present comprehensive completion summary:

```
Short Drama End-to-End Complete!

Project ID: DM-001
Name: 《项目名》
Type: Short Drama (25 episodes × 30s)
Visual Style: 风格名

Pipeline Summary:
  Phase 1 (Script): ✅ 25 episodes, 50 video segments
  Phase 2 (Media): ✅ X images, Y videos generated
  Phase 3 (Submit): ✅ Z succeeded, W failed

Output: projects/DM-001_xxxx/

Failed Videos:
  - EP01-A: reason
  - EP15-B: reason

Retry: python3 submit_project.py --retry-failed
```

## Must Follow

- Always confirm project type before starting
- Always get user confirmation after Phase 1 (script review)
- Always confirm visual style before Phase 2
- Always confirm before starting video generation (expensive/long)
- Track overall status in `metadata.json` (`scripted` → `media_ready` → `submitted`)

## Must Avoid

- Do not skip Phase 1 script review — bad script = bad output
- Do not start video generation without user confirmation
- Do not submit if storyboard images are missing
- Do not modify Phase 2/3 scripts from the skill templates

## Delegation Reference

| Phase | Skill to Delegate |
|-------|------------------|
| Script | `../produce-anime/SKILL.md` |
| Media generation | `../generate-media/SKILL.md` |
| Video submission | `../submit-anime-project/SKILL.md` |

## Project Metadata States

```json
{
  "project_id": "DM-001",
  "project_type": "drama",
  "status": "scripted",
  "phases": {
    "phase1_script": "completed",
    "phase2_media": "pending",
    "phase3_submit": "pending"
  }
}
```

Valid status transitions:
- `scripted` → `media_ready` (after Phase 1)
- `media_ready` → `media_partial` (Phase 2 partial)
- `media_partial` → `media_ready` (Phase 2 resumed)
- `media_ready` → `submitted` (after Phase 3)

## Official Documentation

| Resource | URL |
|----------|-----|
| MiniMax Platform Docs | https://platform.minimax.io/docs |
| Visual Style Presets | `.config/visual_styles.json` |