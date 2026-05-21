# Storyboard Config Schema

> Part of the `produce-anime` skill. This defines the JSON schema for each episode's `storyboard_config.json`.

## Overview

Each episode has one `storyboard_config.json` containing two parts: `part_a` (upper, 0:00-0:15) and `part_b` (lower, 0:15-0:30). Each part has a 9-grid storyboard.

## Full Schema

```json
{
  "video_id_prefix": "DM-001-EP01",
  "episode": 1,
  "episode_title": "Episode title",
  "total_duration_seconds": 30,
  "fps": 24,
  "resolution": "1920x1080",
  "aspect_ratio": "16:9",
  "style": "short_drama",
  "visual_style": {
    "style_id": 1,
    "style_name": "Cinematic Film",
    "camera": "Panavision Sphero 65 and Hasselblad Lenses",
    "film_stock": "Vision3 500T 5219",
    "filter": "ND0.6, Diffusion Filter 1/4",
    "focal_length": "65mm",
    "aperture": "f/2.0",
    "prompt_suffix": "shot on Panavision..."
  },
  "subtitle": false,
  "synopsis": "Episode synopsis (100 chars)",
  "emotion_tone": "Emotion tone",
  "connection": {
    "from_previous": "Connection from previous episode",
    "to_next": "Setup for next episode"
  },

  "part_a": {
    "video_id": "DM-001-EP01-A",
    "label": "上",
    "time_range": "00:00-00:15",
    "duration_seconds": 15,
    "scene_refs": ["scene_01"],
    "prop_refs": [],
    "atmosphere": {
      "overall_mood": "Overall mood description",
      "color_palette": ["#色值1", "#色值2", "#色值3"],
      "lighting": "Lighting description",
      "weather": "Weather/environment"
    },
    "video_prompt": "English prompt for AI video generation (15s), 16:9, no subtitles.",
    "bgm": {
      "description": "Background music description",
      "mood": "Music mood keywords"
    },
    "storyboard_9grid": [
      {
        "grid_number": 1,
        "time_start": 0.0,
        "time_end": 1.67,
        "scene_description": "Scene description (50 chars, includes action, expression, lighting)",
        "camera": {
          "type": "远景|中景|近景|特写",
          "movement": "固定|推|拉|摇|移|跟",
          "angle": "平视|俯视|仰视"
        },
        "characters": [
          {
            "name": "角色名",
            "action": "Action description",
            "expression": "Expression",
            "position": "左|中|右"
          }
        ],
        "dialogue": {
          "speaker": "角色名（无对话则为null）",
          "text": "Chinese dialogue content",
          "emotion": "语气/情感"
        },
        "atmosphere": "格内氛围描述",
        "sfx": "Sound effect description",
        "ai_image_prompt": "English prompt: character, composition, lighting, mood, 16:9. [visual_style.prompt_suffix appended automatically]"
      }
    ]
  },

  "part_b": { /* same structure as part_a */ }
}
```

## 9-Grid Layout (3x3)

Each part covers 15 seconds with 9 panels, each ~1.67 seconds:

```
| 格1 (0.0-1.67s)   | 格2 (1.67-3.33s)  | 格3 (3.33-5.0s)  |
| 格4 (5.0-6.67s)   | 格5 (6.67-8.33s)  | 格6 (8.33-10.0s) |
| 格7 (10.0-11.67s) | 格8 (11.67-13.33s)| 格9 (13.33-15.0s)|
```

- 9 grids × 1.67s ≈ 15 seconds
- `scene_refs` and `prop_refs` arrays list referenced scene and prop IDs
- `ai_image_prompt` is the English prompt for storyboard image generation (prompt_suffix appended automatically)

## Key Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `subtitle` | boolean | Yes | Always `false` (no subtitles) |
| `scene_refs` | string[] | Yes | Referenced scene IDs from `scene_bible.md` |
| `prop_refs` | string[] | Yes | Referenced prop IDs from `prop_bible.md` |
| `visual_style.prompt_suffix` | string | Yes | Camera/film style injected into all AI prompts |
