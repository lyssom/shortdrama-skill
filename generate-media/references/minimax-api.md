# MiniMax API Reference

> Part of the `generate-media` skill. MiniMax official docs: https://platform.minimax.io/docs

## Async Task Pattern

All MiniMax generation tasks use the same async pattern:

```
1. Submit task (POST) → get task_id
2. Poll for status (GET) → check "Pending" / "Processing" / "Success" / "Failed"
3. Success → get result URL → download
```

## Image Generation API

**Endpoint**: `POST {api_host}/v1/image/generation`

**Request**:
```json
{
  "model": "image-01",
  "prompt": "English prompt",
  "n": 1,
  "aspect_ratio": "16:9"
}
```

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `model` | string | Yes | `image-01` | Image generation model |
| `prompt` | string | Yes | — | English prompt |
| `n` | number | No | 1 | Number of images |
| `aspect_ratio` | string | No | `1:1` | `16:9`, `9:16`, `1:1`, `3:4`, `4:3` |

**Query**: `GET {api_host}/v1/query/image_generation?task_id={task_id}`

**Response**:
```json
{
  "code": 0,
  "status": "Success",
  "result": [{"url": "https://cdn.minimax.chat/image/xxx.png", "index": 0}]
}
```

**Status values**: `Pending` | `Processing` | `Success` | `Failed`

## Video Generation API

**Endpoint**: `POST {api_host}/v1/video_generation`

**Request**:
```json
{
  "model": "hailuo-02",
  "prompt": "English prompt",
  "first_frame_image": "data:image/png;base64,...",
  "duration": 10,
  "aspect_ratio": "16:9"
}
```

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `model` | string | Yes | `hailuo-02` | Video model: `hailuo-02` (recommended) or `i2v-01` |
| `prompt` | string | Yes | — | English video prompt |
| `first_frame_image` | string | No | — | First frame as base64 Data URI |
| `duration` | number | No | 5 | Duration in seconds, max 10 |
| `aspect_ratio` | string | No | `16:9` | `16:9`, `9:16`, `1:1` |

**Query**: `GET {api_host}/v1/query/video_generation?task_id={task_id}`

**Response**:
```json
{
  "code": 0,
  "status": "Success",
  "file": {"download_url": "https://cdn.minimax.chat/video/xxx.mp4", "file_id": "file_xxx"}
}
```

## Model Descriptions

| Model | Type | Use For | Max Duration |
|-------|------|---------|--------------|
| `image-01` | Image | Character refs, scene refs, storyboard images | N/A |
| `hailuo-02` | Video | Final video generation | 10s per call |
| `i2v-01` | Video | Image-to-video (reference-based) | 10s per call |

## Authentication

```python
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
```

## Rate Limiting Recommendations

| Operation | Interval |
|-----------|----------|
| Image generation submission | 2 seconds |
| Video generation submission | 5 seconds |
| Image status query | 3 seconds |
| Video status query | 10 seconds |

## Timeout Settings

| Operation | Recommended Timeout |
|-----------|--------------------|
| Task submission | 60 seconds |
| Image generation completion | 10 minutes |
| Video generation completion | 30 minutes |
| File download | 300 seconds |
