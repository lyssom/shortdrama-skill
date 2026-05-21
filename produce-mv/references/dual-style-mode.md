# Dual Visual Style Mode

> Part of the `produce-mv` skill. MV uniquely supports dual visual styles (e.g., "realistic world" + "fantasy world") that alternate throughout the video.

## Overview

Dual style mode is configured in `metadata.json`:

```json
{
  "visual_style": {
    "mode": "dual",
    "style_a": {
      "name": "灰暗现实主义",
      "description": "Crowded, oppressive modern city, cold grey/dark blue tones, handheld camera, film grain",
      "style_id": null,
      "prompt_suffix": "handheld camera, film grain, desaturated cold tones, blue-grey color palette, urban isolation"
    },
    "style_b": {
      "name": "东方赛博神话",
      "description": "Grand digital mythology space, gilded/neon blue, stable cinematic camera, weightlessness",
      "style_id": null,
      "prompt_suffix": "epic cyber mythology, golden and neon blue palette, weightless atmosphere, digital particles, majestic scale"
    }
  }
}
```

## Style Activation

| Level | Field | Values | Description |
|-------|-------|--------|-------------|
| Segment | `active_visual_mode` | `"style_a"` or `"style_b"` | Default style for entire segment |
| Grid | `visual_mode` | `"style_a"` or `"style_b"` | Override for specific grid (allows within-segment switching) |

## Grid-Level Switching

In a single 15-second segment, you can switch styles mid-segment:

```json
{
  "grid_number": 5,
  "visual_mode": "style_b",
  "transition": {
    "type": "glitch",
    "description": "Reality shatters into digital mythology"
  }
}
```

## Style Contrast Guidelines

| Element | Style A | Style B |
|---------|---------|---------|
| Color palette | Muted, desaturated | Vibrant, high contrast |
| Camera | Handheld, intimate | Stable, epic |
| Lighting | Natural, available | Dramatic, stylized |
| Mood | Grounded, tense | Transcendent, awe |
| Transitions | Hard cuts | Smooth/glitch dissolves |

## Style Design Principles

1. **Contrast is key** — the two styles should be visually distinct but compositionally compatible
2. **Map to narrative** — style A represents one world/state, style B represents another
3. **Prompt suffix** — each style needs its own `prompt_suffix` describing the visual characteristics
4. **Realistic IDs** — `style_id` is typically `null` for custom dual-style modes (not from `visual_styles.json`)

## Single Style Mode

MV can also use single style (same as short drama). In that case:
- `visual_style.mode` = `"single"` or omitted
- `visual_style.style_id` = a valid ID from `visual_styles.json`
- No `style_a`/`style_b` fields
