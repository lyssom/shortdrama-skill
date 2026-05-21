# Project Directory Structure

> Part of the `produce-anime` skill.

## Global Index

```
projects/
├── index.json                           # Global project index (all works)
└── DM-001_xxxx/                         # Single work directory
```

`index.json` manages the `DM-XXX` numbering sequence across all projects.

## Single Work Directory

```
DM-001_xxxx/
├── metadata.json                         # Work metadata (type, style, status)
├── script/
│   └── full_script.md                    # Complete script (25 episodes)
├── characters/
│   ├── character_bible.md               # Character design bible
│   └── ref_index.json                   # Character reference image index
├── scenes/
│   ├── scene_bible.md                   # Scene design bible
│   └── ref_index.json                   # Scene reference image index
├── props/
│   ├── prop_bible.md                    # Prop design bible
│   └── ref_index.json                   # Prop reference image index
├── episodes/
│   ├── EP01/
│   │   ├── dialogue.md                  # Episode dialogue (Chinese, no subtitles)
│   │   └── storyboard_config.json       # Storyboard config (9-grid × 2 parts)
│   ├── EP02/
│   └── ... (EP01-EP25)
├── media_index.json                     # [After media generation] All media files
├── video_index.json                     # Video numbering management
└── submission_report.json               # [After submission] Video generation report
```

## Metadata.json Format

```json
{
  "project_id": "DM-001",
  "project_name": "Work name",
  "visual_style": {
    "style_id": 1,
    "style_name": "Cinematic Film",
    "prompt_suffix": "shot on Panavision..."
  },
  "status": "scripted"
}
```

## Episode Content (per episode)

Each `EPxx/` directory:
- `dialogue.md`: All Chinese dialogue for Part A and Part B, no subtitles
- `storyboard_config.json`: 9-grid storyboard for both parts, with scene/prop references

## Video Naming

| Video | File Name | Duration |
|-------|-----------|----------|
| EP01 Part A | `DM-001-EP01-A.mp4` | 15s |
| EP01 Part B | `DM-001-EP01-B.mp4` | 15s |
| EP25 Part A | `DM-001-EP25-A.mp4` | 15s |
| EP25 Part B | `DM-001-EP25-B.mp4` | 15s |

## Total Statistics

| Metric | Count |
|--------|-------|
| Total episodes | 25 |
| Parts per episode | 2 (A/B) |
| Total videos | 50 |
| Grids per part | 9 |
| Total storyboard grids | 450 |
| Total duration | 12m 30s (750s) |
