# Task Format Reference

> Part of the `submit-anime-project` skill.

## Submission Report Format

Generated at project root as `submission_report.json`:

```json
{
  "project_id": "DM-001",
  "submitted_at": "2026-04-30T12:00:00Z",
  "api_host": "https://api.minimax.chat",
  "video_model": "hailuo-02",
  "total_tasks": 50,
  "completed_tasks": 48,
  "failed_tasks": 2,
  "task_ids": ["task_abc123", "task_def456"],
  "failed_items": [
    {
      "video_id": "DM-001-EP15-A",
      "task_id": "task_xyz",
      "error": "Generation timeout"
    }
  ]
}
```

## Storyboard Config Input

The skill reads `storyboard_config.json` from each episode directory:

```json
{
  "video_id_prefix": "DM-001-EP01",
  "episode": 1,
  "episode_title": "Episode title",
  "part_a": {
    "video_id": "DM-001-EP01-A",
    "duration_seconds": 15,
    "atmosphere": { "overall_mood": "..." },
    "storyboard_9grid": [
      {
        "grid_number": 1,
        "time_start": 0.0,
        "time_end": 1.67,
        "scene_description": "...",
        "camera": { "type": "远景", "movement": "固定", "angle": "平视" },
        "dialogue": { "text": "对话内容", "emotion": "激动" }
      }
    ]
  },
  "part_b": { ... }
}
```

## Video Prompt Building

The script builds a video prompt by:
1. Iterating the 9-grid `storyboard_9grid` array
2. For each grid: concatenating `scene_description`, camera info, mood, and dialogue
3. Adding overall atmosphere and background music mood

## Expected Input Files

For a complete submission, the project directory must contain:

```
DM-001_xxxx/
├── metadata.json
├── video_index.json
├── episodes/
│   ├── EP01/
│   │   ├── storyboard_config.json
│   │   ├── DM-001-EP01-A_storyboard.png
│   │   └── DM-001-EP01-B_storyboard.png
│   └── ...
```

## Output Files

After submission, each episode directory gets:
- `DM-001-EPxx-A.mp4` (Part A video)
- `DM-001-EPxx-B.mp4` (Part B video)

Retry mode (`--retry-failed`) skips videos that already exist and only submits previously failed tasks.
