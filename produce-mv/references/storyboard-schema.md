# MV Storyboard Config Schema

> Part of the `produce-mv` skill. Differs from drama (produce-anime) by having `music_sync`, `active_visual_mode`, `lyrics_at_grid`, and `transition` fields. No `part_a`/`part_b` split.

## Full Schema

```json
{
  "video_id": "MV-001-SEG01",
  "project_type": "mv",
  "segment": 1,
  "total_segments": 16,
  "segment_title": "段落标题",
  "duration_seconds": 15,
  "fps": 24,
  "resolution": "1920x1080",
  "aspect_ratio": "16:9",
  "style": "music_video",
  "visual_style": {
    "style_id": 1,
    "style_name": "Cinematic Film",
    "prompt_suffix": "..."
  },
  "active_visual_mode": "style_a",
  "subtitle": false,

  "music_sync": {
    "time_range_in_song": "0:00-0:15",
    "lyrics": "Corresponding lyrics (may have multiple lines)",
    "music_section": "intro|verse|chorus|bridge|outro",
    "tempo": "slow|medium|fast",
    "emotion_curve": "building|peak|release|transition"
  },

  "scene_refs": ["scene_01"],
  "prop_refs": [],
  "character_refs": ["主角"],

  "atmosphere": {
    "overall_mood": "Segment atmosphere description",
    "color_palette": ["#色值1", "#色值2", "#色值3"],
    "lighting": "Lighting description",
    "weather": "Weather/environment"
  },

  "video_prompt": "English prompt for AI video generation (15s).",

  "bgm": {
    "description": "Music characteristics for this segment",
    "mood": "Music mood keywords",
    "instruments": "Main instruments",
    "dynamics": "Dynamics (crescendo/decrescendo/sudden fortissimo)"
  },

  "storyboard_9grid": [
    {
      "grid_number": 1,
      "time_start": 0.0,
      "time_end": 1.67,
      "scene_description": "Scene description (50 chars, includes action, expression, lighting)",
      "lyrics_at_grid": "Lyrics for this grid (if any)",
      "camera": {
        "type": "远景|中景|近景|特写",
        "movement": "固定|推|拉|摇|移|跟|环绕|航拍",
        "angle": "平视|俯视|仰视|主观",
        "special": "子弹时间|延时摄影|手持晃动 (optional)"
      },
      "characters": [
        {
          "name": "角色名",
          "action": "Action description",
          "expression": "Expression",
          "position": "左|中|右"
        }
      ],
      "visual_mode": "style_a|style_b",
      "transition": {
        "type": "cut|dissolve|match_cut|glitch|shatter|none",
        "description": "Transition description (if any)"
      },
      "atmosphere": "格内氛围描述",
      "sfx": "Sound effect description",
      "ai_image_prompt": "English prompt: character, composition, lighting, mood, 16:9. [visual_style.prompt_suffix appended]"
    }
  ]
}
```

## MV vs Drama Differences

| Field | Drama (produce-anime) | MV (produce-mv) |
|-------|----------------------|------------------|
| Content unit | Part A/B per episode | Single segment (15s) |
| Numbering | EP01-EP25-A/B | SEG01-SEGxx |
| Drive | Plot | Music rhythm |
| Music sync | None | `music_sync` section |
| Lyrics | Dialogue table | `lyrics_at_grid` per grid |
| Visual modes | Single style | `active_visual_mode` + dual style |
| Transitions | Cut only | Rich (cut/dissolve/glitch/shatter) |
| Scene refs | `scene_refs` array | `scene_refs` + `character_refs` |

## 9-Grid Layout

Same as drama (3×3, 16:9, ~1.67s per grid), but each grid can specify `visual_mode` for dual-style switching.

## Key MV-Specific Fields

| Field | Description |
|-------|-------------|
| `music_sync` | Song timing, lyrics, section type, tempo, emotion curve |
| `lyrics_at_grid` | Per-grid lyric text (no dialogue table) |
| `active_visual_mode` | `style_a` or `style_b` for the whole segment |
| `visual_mode` | Per-grid style override |
| `transition` | Type + description for between-grid transitions |
| `character_refs` | Characters appearing in this segment |
