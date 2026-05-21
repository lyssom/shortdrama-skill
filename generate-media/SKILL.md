---
name: generate-media
description: "This skill should be used when the user wants to generate images and videos for a short drama project — creating character reference images, scene 4-grid images, prop 3-view images, and 9-grid storyboard images, plus final videos via MiniMax API. Reads from an existing project directory produced by produce-anime. Keywords: image generation, video generation, MiniMax, Hailuo, storyboard images, character reference images, media generation, visual style."
---

# Short Drama Media Generation Skill (Generate Media)

## Overview

Converts a short drama project (produced by `produce-anime`) into actual media: images and videos via MiniMax API. Executes 4 phases: character/scene/prop reference images → 9-grid storyboard images per episode → final videos.

## Required Clarifications

1. **Target project**: Which project to generate media for? (e.g., `DM-001` or latest project)
2. **Episode range**: Generate for all 25 episodes, or a specific range (e.g., EP01-EP05)?
3. **Media type**: Full generation (images + video), images only, or skip video?

## Optional Clarifications

1. **Visual style preference**: Ask the user to select from `visual_styles.json` if not already set in `metadata.json`.
2. **Skip existing**: Confirm whether to skip already-generated files (default: yes, skip existing).

## Before Implementation

Gather context to ensure successful execution:

| Source | Gather |
|--------|--------|
| **Codebase** | Verify `characters/character_bible.md`, `scenes/scene_bible.md`, `props/prop_bible.md` exist; check episode range |
| **Conversation** | Project ID, episode range, media type preference |
| **Skill References** | MiniMax API patterns from `references/minimax-api.md`; naming conventions from `references/naming-conventions.md` |

## Execution Flow

**Step 1 — Determine target project**: Locate project directory by ID or pick latest from `projects/index.json`.

**Step 2 — Generate Python script**: Create `generate_media.py` in the project directory using `scripts/generate_media.py` as the source.

**Step 3 — Execute script**: Run with appropriate arguments for the episode range and media type.

**Step 4 — Verify results**: Confirm all expected files exist per the naming conventions.

For detailed implementation, see `scripts/generate_media.py`. For API schemas and rate limits, see `references/minimax-api.md`. For file naming rules, see `references/naming-conventions.md`.

## Official Documentation

| Resource | URL | Use For |
|----------|-----|---------|
| MiniMax Platform Docs | https://platform.minimax.io/docs | API reference, rate limits |
| MiniMax Image API | https://platform.minimax.io/docs | Image generation details |
| MiniMax Video API | https://platform.minimax.io/docs | Video generation details |

## Prerequisites

1. MiniMax API Key configured in `.config/api_keys.json` or as `MINIMAX_API_KEY` env var
2. Python `requests` and `Pillow` packages installed
3. Valid project directory with `character_bible.md`, `storyboard_config.json` files
4. Visual style selected (from `metadata.json` or user clarification)

## Must Follow

- Use `ask_questions` to confirm visual style before generating if not already set in `metadata.json`
- Read visual style `prompt_suffix` from `metadata.json` and inject into all AI image/video prompts
- Skip files that already exist to support resumable generation
- Poll with 10-second intervals; set 30-minute timeout for video generation
- Set 3-second intervals, 10-minute timeout for image generation

## Must Avoid

- Do not generate without verifying API key is configured
- Do not modify the `subtitle: false` field in any configuration
- Do not regenerate files that already exist unless explicitly requested
- Do not exceed MiniMax rate limits (see `references/minimax-api.md`)

## Execution Checklist

- [ ] Target project directory located and verified
- [ ] MiniMax API Key configured
- [ ] `requests` and `Pillow` installed
- [ ] Visual style confirmed (ask user if not in `metadata.json`)
- [ ] `generate_media.py` script created in project directory
- [ ] Phase 1: Character reference images generated (3 per character)
- [ ] Phase 1B: Scene 4-grid images generated
- [ ] Phase 1C: Prop 3-view images generated
- [ ] Phase 2: Storyboard images generated (2 per episode)
- [ ] Phase 3: Videos generated (if not `--images-only`)
- [ ] `media_index.json` and `ref_index.json` files generated
- [ ] Report generation statistics to user

## Output Example

```
Short Drama Media Generation Complete!

Project: DM-001 (灯火归途)
Visual Style: Dark Thriller

Phase 1 - Character Reference Images: 9 images
Phase 1B - Scene 4-Grid Images: 2 images
Phase 1C - Prop 3-View Images: 1 image
Phase 2 - Storyboard Images: 50 images (25 x 2)
Phase 3 - Videos: 50 videos (25 x 2)

Total: 112 media files
Directory: projects/DM-001_dhgt/
```

## Script Usage

```bash
# Full pipeline: images + video (all 25 episodes)
python3 generate_media.py

# Images only (no video generation)
python3 generate_media.py --images-only

# Specific episode range (e.g., EP01-EP05)
python3 generate_media.py 1 5

# Skip character ref generation (use existing)
python3 generate_media.py 1 25 --skip-chars

# Skip video generation (use existing images)
python3 generate_media.py 1 25 --skip-video
```
