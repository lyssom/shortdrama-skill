---
name: produce-mv
description: "This skill should be used when the user wants to create a music video (MV) — generating complete MV storyboards, storyboard configurations, and MiniMax video generation tasks from song lyrics or existing MV scripts. Supports importing user-provided character/scene reference images from specified folders. Keywords: MV, music video, lyrics, storyboard, video generation, MiniMax, music sync."
---

# MV Production Skill (Produce MV)

## Overview

Generates a complete music video (MV) project from song lyrics or an existing MV script. Supports importing user-provided reference images, dual visual style modes, music synchronization, and music-video-specific storyboard formats. Uses `MV-XXX` numbering (separate from drama `DM-XXX`).

Differs from short drama (`produce-anime`) in being music-driven, segment-based (15s each, no A/B split), with music sync fields, lyric synchronization, and optional dual visual style switching.

## Required Clarifications

1. **Song/lyrics source**: Provide lyrics text, song name, or path to an existing MV script file?
2. **Visual style mode**: Single style (uniform) or dual style (e.g., realistic + fantasy, alternating)?
3. **Reference materials folder**: Does the user have existing character/scene images to import?

## Optional Clarifications

1. **MV type**: Narrative, conceptual, performance-based, or hybrid?
2. **Dual style names**: If dual mode, what are the two styles called and described?
3. **Target audience**: Youth, general, niche?

## Before Implementation

Gather context to ensure successful execution:

| Source | Gather |
|--------|--------|
| **Codebase** | Check `projects/index.json` for MV numbering; check if any existing materials exist |
| **Conversation** | Song source, style mode, material folder path, MV type |
| **Skill References** | Schema from `references/storyboard-schema.md`; music sync from `references/music-sync.md`; dual style from `references/dual-style-mode.md`; compatibility from `references/compatibility.md` |

## Execution Flow

**Step 1 — Initialize project**: Read `projects/index.json`, assign `MV-XXX` number, create project directory.

**Step 2 — Import assets** (if provided): Scan user's specified folder, classify files, confirm mapping via `ask_questions`, copy to project directories, update `ref_index.json` files.

**Step 3 — Create MV script**: Parse user-provided script or create from lyrics. Generate `script/mv_script.md` with song structure analysis, segment outlines, lyric sync.

**Step 4 — Design assets**: Generate `character_bible.md`, `scene_bible.md`, `prop_bible.md` (imported assets marked as `source: "imported"`).

**Step 4B — Asset completeness check**: Run `scripts/check_assets.py` to identify missing assets. Offer auto-generation via `generate-media` or manual import.

**Step 5 — Generate storyboard configs**: For each segment (SEG01-SEGxx), generate `storyboard_config.json` with music sync, 9-grid storyboard, visual mode, transitions.

**Step 6 — Create indexes**: Generate `video_index.json` and update `projects/index.json`.

**Step 7 — Generate video tasks** (after media generation): Generate `video_project_tasks.json` with MiniMax prompts using `(@filename)` references.

For detailed schemas and music sync rules, see files in `references/`.

## Official Documentation

| Resource | URL | Use For |
|----------|-----|---------|
| MiniMax Platform Docs | https://platform.minimax.io/docs | API reference |
| Visual Style Presets | `.config/visual_styles.json` | Single-style presets |
| Music Sync Guide | `references/music-sync.md` | Lyric-timeline alignment |
| Dual Style Mode | `references/dual-style-mode.md` | Style switching setup |

## Must Follow

- Map every visual beat to a music beat (chorus = most impactful visuals)
- Mark imported assets as `source: "imported"` in `ref_index.json`
- Each segment must have `music_sync` section (lyrics, section type, tempo, emotion curve)
- Use `(@filename)` syntax in video prompts to reference reference images
- Every prompt must include standard exclusion: no speech bubbles, no text, no split panels

## Must Avoid

- Do not treat MV segments like drama episodes (no Part A/B split)
- Do not ignore music rhythm in storyboard timing
- Do not skip the asset completeness check — missing refs break video prompt quality
- Do not use drama-style prompts for MV (must include lyrics sync, visual mode)
- Do not submit to MiniMax without first checking all referenced assets are ready

## Execution Checklist

### Phase 1: MV Script Production

- [ ] `projects/index.json` updated with MV entry
- [ ] `metadata.json` created with `project_type: "mv"`
- [ ] User assets imported and classified (if provided)
- [ ] `mv_script.md` with song structure analysis
- [ ] `character_bible.md` / `scene_bible.md` / `prop_bible.md` created
- [ ] Asset completeness check run (`scripts/check_assets.py`)
- [ ] Missing assets resolved (auto-generate or manual import)
- [ ] All segments (SEG01-SEGxx) have `storyboard_config.json`
- [ ] All configs have `music_sync` section
- [ ] `video_index.json` generated

### Phase 2: Media Generation (generate-media skill)

- [ ] All reference images present
- [ ] Storyboard images generated

### Phase 3: Video Task Generation

- [ ] `video_project_tasks.json` generated with all segment tasks
- [ ] All prompts use `(@filename)` references
- [ ] All reference files listed in `referenceFiles`

## Output Example

```
MV Production Complete!

Project: MV-001
Song: XWOW-凡人歌
MV Type: Narrative + Conceptual
Style: Dual mode
  - Style A「灰暗现实主义」: cold tones, handheld
  - Style B「东方赛博神话」: golden/neon, epic

Total Segments: 16 (4 minutes)
Project directory: projects/MV-001_frc/

Content Statistics:
  - MV script: 1
  - Character designs: 3
  - Scene designs: 4
  - Imported assets: 2
  - Segment configs: 16 (144 grids)
  - Total videos: 16

Next:
  1. Run generate-media to create reference images
  2. Run produce-mv Step 7 to generate video_project_tasks.json
  3. Run submit-anime-project to submit to MiniMax
```

## MV vs Drama Reference

| Aspect | Drama (produce-anime) | MV (this skill) |
|--------|----------------------|-----------------|
| Structure | 25 eps × 2 parts | N segments × 1 part |
| Duration | 30s/episode | 15s/segment |
| Numbering | `DM-XXX-EPnn-A/B` | `MV-XXX-SEGnn` |
| Drive | Plot | Music rhythm |
| Dialogue | Chinese dialogue | Lyrics |
| Asset import | Auto-generate all | Import + generate |
| Visual styles | Single uniform | Single or dual alternating |
| Key field | `dialogue` | `music_sync` + `lyrics_at_grid` |
