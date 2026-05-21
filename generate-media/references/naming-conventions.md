# File Naming Conventions

> Part of the `generate-media` skill. See `scripts/generate_media.py` for generation logic.

## Character Reference Images

Each character gets 3 reference images:

```
characters/
├── character_bible.md           # Character design (script phase)
├── ref_index.json               # Reference index (generated)
├── {角色名}_front.png           # Front full body view
├── {角色名}_face.png            # Face close-up
└── {角色名}_side.png            # Side three-quarter view
```

Naming pattern: `{char_name}_{suffix}.png` where suffix is one of `front`, `face`, `side`.

## Scene Reference Images

Each scene gets 1 composite 4-grid reference image (2x2: front / left-45 / right-45 / back):

```
scenes/
├── scene_bible.md               # Scene design (script phase)
├── ref_index.json               # Reference index (generated)
├── scene_01_ref.png             # 4-grid composite: front/left45/right45/back
├── scene_02_ref.png
└── ...
```

Naming pattern: `{scene_id}_ref.png` where `scene_id` is defined in `scene_bible.md`.

## Prop Reference Images

Each prop gets 1 composite 3-view reference image (1x3: front / side / top-down):

```
props/
├── prop_bible.md                # Prop design (script phase)
├── ref_index.json               # Reference index (generated)
├── prop_01_ref.png              # 3-view composite: front/side/top
├── prop_02_ref.png
└── ...
```

Naming pattern: `{prop_id}_ref.png` where `prop_id` is defined in `prop_bible.md`.

## Episode Media Files

Each episode gets 2 storyboard images and 2 videos (Part A and Part B):

```
episodes/
├── EP01/
│   ├── dialogue.md              # Dialogue script (script phase)
│   ├── storyboard_config.json   # Storyboard config (script phase)
│   ├── {project_id}-EP01-A_storyboard.png   # Part A storyboard image
│   ├── {project_id}-EP01-B_storyboard.png   # Part B storyboard image
│   ├── {project_id}-EP01-A.mp4               # Part A video
│   └── {project_id}-EP01-B.mp4               # Part B video
├── EP02/
└── ...
```

Naming pattern:
- Storyboard: `{project_id}-EP{nn}-{A|B}_storyboard.png`
- Video: `{project_id}-EP{nn}-{A|B}.mp4`

Example for project DM-001:
- `DM-001-EP01-A_storyboard.png`
- `DM-001-EP01-A.mp4`
- `DM-001-EP25-B_storyboard.png`
- `DM-001-EP25-B.mp4`

## Reference Index Files

Each reference type has a `ref_index.json` mapping names to file paths:

```json
// characters/ref_index.json
{
  "林策": [
    "characters/林策_front.png",
    "characters/林策_face.png",
    "characters/林策_side.png"
  ],
  "沈璃": [...]
}

// scenes/ref_index.json
{
  "scene_01": "scenes/scene_01_ref.png",
  "scene_02": "scenes/scene_02_ref.png"
}

// props/ref_index.json
{
  "prop_01": "props/prop_01_ref.png"
}
```

## Skip Logic

The generation script skips files that already exist. Delete specific files to regenerate them.

## Media Index

Project root gets a `media_index.json` summarizing all generated files:

```json
{
  "characters": [{"filename": "...", "size_bytes": ...}],
  "scenes": [{"filename": "...", "size_bytes": ...}],
  "props": [{"filename": "...", "size_bytes": ...}],
  "episodes": [{"episode": "EP01", "files": [...]}]
}
```
