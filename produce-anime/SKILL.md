---
name: produce-anime
description: "This skill should be used when the user wants to create a complete short drama series — generating the script, character designs, scene designs, prop designs, 9-grid storyboards, and storyboard configurations for 25 episodes (30s each, split into two 15s parts). Media generation is handled separately via MiniMax API. Keywords: short drama, film, script, storyboard, character design, MiniMax."
---

# Short Drama Production Skill (Produce Anime)

## Overview

Generates a complete short drama project from scratch: full script, character/scene/prop designs, episode-by-episode dialogue and 9-grid storyboards. Produces 25 episodes of 30 seconds each (Part A + Part B), totaling 50 video segments and 450 storyboard grids. Media generation is handled by the `generate-media` skill separately.

## Required Clarifications

1. **Genre/theme**: What type of story? (e.g., sci-fi, romance, mystery, cyberpunk). If unspecified, pick an interesting original genre.
2. **Visual style**: Which style from `visual_styles.json`? (select by name, ID, or Chinese name). Default: `default_style_id`.
3. **Character count**: How many main characters? (e.g., 3 main characters)

## Optional Clarifications

1. **Specific plot elements**: Any key plot points, themes, or settings to include?
2. **Target audience**: Youth, all ages, etc.?

## Before Implementation

Gather context to ensure successful execution:

| Source | Gather |
|--------|--------|
| **Codebase** | Check `projects/index.json` for current project numbering; check `.config/visual_styles.json` for available styles |
| **Conversation** | User's genre preference, character count, visual style |
| **Skill References** | Directory structure from `references/directory-structure.md`; storyboard schema from `references/storyboard-schema.md`; content standards from `references/content-standards.md` |

## Execution Flow

**Step 1 — Initialize project**: Read `projects/index.json`, assign next `DM-XXX` number, create project directory structure.

**Step 2 — Write script**: Generate `script/full_script.md` with story arc, episode outlines, character relationships.

**Step 3 — Design characters**: Generate `characters/character_bible.md` with appearance, personality, AI drawing prompts.

**Step 4 — Design scenes**: Generate `scenes/scene_bible.md` with 3-6 core recurring scenes and AI drawing prompts.

**Step 5 — Design props**: Generate `props/prop_bible.md` with 2-5 narratively significant props and AI drawing prompts.

**Step 6 — Generate episodes**: For EP01-EP25, generate `dialogue.md` (Chinese dialogue, no subtitles) and `storyboard_config.json` (9-grid × 2 parts).

**Step 7 — Create indexes**: Generate `video_index.json` and update `projects/index.json`.

For detailed schemas, checklists, and content standards, see the files in `references/`.

## Official Documentation

| Resource | URL | Use For |
|----------|-----|---------|
| MiniMax Platform Docs | https://platform.minimax.io/docs | API reference |
| Visual Style Presets | `.config/visual_styles.json` | Style configuration |
| MiniMax Image API | https://platform.minimax.io/docs | Reference image generation |
| MiniMax Video API | https://platform.minimax.io/docs | Video generation |

## Must Follow

- Every dialogue line must be Chinese, no subtitles (all conveyed via voice)
- Each episode Part A (0-15s) sets up, Part B (15-30s) climaxes/hooks
- Inject `visual_style.prompt_suffix` into ALL AI image prompts
- Each scene appearing in 3+ episodes needs a reference image entry in `scene_bible.md`
- Each prop with narrative significance needs an entry in `prop_bible.md`
- `subtitle` must always be `false` in storyboard configs

## Must Avoid

- Do not add subtitles to any dialogue or storyboard config
- Do not create reference images for one-off scenes (appears in <3 episodes)
- Do not create props for everyday objects without narrative significance
- Do not exceed 15 characters per dialogue line (concise, character-appropriate)
- Do not skip the episode hook — every episode must end with suspense or emotional beat

## Execution Checklist

### Script Phase

- [ ] `projects/index.json` updated with new project entry
- [ ] `metadata.json` created with visual style
- [ ] `full_script.md` with 25-episode story arc
- [ ] `character_bible.md` with all characters and AI prompts
- [ ] `scene_bible.md` with 3-6 core scenes
- [ ] `props/prop_bible.md` with 2-5 significant props
- [ ] All 25 `EP01-EP25/` directories created
- [ ] Each episode has `dialogue.md` (Chinese, no subtitles)
- [ ] Each episode has `storyboard_config.json` (9-grid × 2 parts)
- [ ] All scene refs and prop refs valid
- [ ] `video_index.json` with all 50 video entries

### Media Phase (generate-media skill)

- [ ] MiniMax API Key configured
- [ ] Visual style confirmed by user
- [ ] Character reference images generated
- [ ] Scene 4-grid images generated
- [ ] Prop 3-view images generated
- [ ] 9-grid storyboard images generated
- [ ] Videos generated

## Output Example

```
Short Drama Script Production Complete!

Project ID: DM-001
Name: 《灯火归途》
Genre: Dark thriller
Visual Style: Dark Thriller (暗黑悬疑)
Total Episodes: 25 (50 video segments)

Project directory: projects/DM-001_dhgt/

Content Statistics:
  - Full script: 1
  - Character designs: 3 characters
  - Scene designs: 4 core scenes
  - Prop designs: 2 significant props
  - Dialogue scripts: 25
  - Storyboard configs: 25 (50 parts, 450 grids)
  - Total videos: 50 (12m 30s total)

Next: Run generate-media skill to create reference images and videos.
```

## Key Schema Reference

See `references/storyboard-schema.md` for the complete `storyboard_config.json` JSON schema including the 9-grid layout and all required fields.
