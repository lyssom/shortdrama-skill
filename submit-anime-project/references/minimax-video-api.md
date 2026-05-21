# MiniMax Video API Reference

> Part of the `submit-anime-project` skill. MiniMax official docs: https://platform.minimax.io/docs

## Async Task Pattern

```
POST /v1/video_generation (submit) → task_id → GET /v1/query/video_generation?task_id=... (poll) → Success → download
```

## Video Generation Endpoint

**Submit**: `POST {api_host}/v1/video_generation`

**Request body**:
```json
{
  "model": "hailuo-02",
  "prompt": "English video description",
  "first_frame_image": "data:image/png;base64,...",
  "duration": 10,
  "aspect_ratio": "16:9"
}
```

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| `model` | Yes | — | `hailuo-02` (recommended) or `i2v-01` |
| `prompt` | Yes | — | English prompt describing the video |
| `first_frame_image` | No | — | First frame as base64 PNG Data URI |
| `duration` | No | 5 | Seconds, max 10 |
| `aspect_ratio` | No | `16:9` | `16:9`, `9:16`, `1:1` |

**Query**: `GET {api_host}/v1/query/video_generation?task_id={task_id}`

**Success response**:
```json
{
  "code": 0,
  "status": "Success",
  "file": {
    "download_url": "https://cdn.minimax.chat/video/xxx.mp4",
    "file_id": "file_xxx"
  }
}
```

**Status values**: `Pending` | `Processing` | `Success` | `Failed`

## Duration Constraints

- Hailuo 02 max: **10 seconds per call**
- Short drama Part: **15 seconds**
- Auto-split strategy: 10s + 5s or wait for longer-duration support

## Authentication

```python
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
```

## Recommended Defaults

```json
{
  "video_model": "hailuo-02",
  "aspect_ratio": "16:9",
  "duration": 10,
  "api_host": "https://api.minimax.chat"
}
```

## Rate Limiting

| Operation | Interval |
|-----------|----------|
| Video submission | 5 seconds between calls |
| Status polling | 10 seconds between calls |
| Polling timeout | 30 minutes per task |
