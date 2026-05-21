# Music Synchronization

> Part of the `produce-mv` skill.

## Music Sync Section

Each MV segment's `storyboard_config.json` includes a `music_sync` section:

```json
"music_sync": {
  "time_range_in_song": "0:15-0:30",
  "lyrics": "对应的歌词文本（可含多句）",
  "music_section": "verse|chorus|bridge|pre-chorus|intro|outro|instrumental",
  "tempo": "slow|medium|fast",
  "emotion_curve": "building|peak|release|transition|sustain"
}
```

## Song Structure Analysis

When creating MV from lyrics, first analyze song structure:

| Section | Description | Typical Duration | Visual Strategy |
|---------|-------------|-----------------|-----------------|
| Intro | Instrumental opening | 15-30s | Establish setting/mood |
| Verse 1 | First narrative stanza | 30-45s | Build story, slower pace |
| Pre-chorus | Tension building | 15-30s | Increase energy, color shift |
| Chorus | Peak emotional/energetic | 30-60s | Maximum visual impact |
| Verse 2 | Second stanza | 30-45s | Continue narrative |
| Chorus 2 | Repeat with variation | 30-60s | Enhanced visuals |
| Bridge | Contrast section | 15-30s | Change mood, style shift |
| Outro | Closing | 15-30s | Resolution |

## Segment Timing

- Each segment = 15 seconds
- Segment count = ceil(song_duration_seconds / 15)
- Example: 4-minute song = 240s = 16 segments

## Lyric Synchronization

| Technique | Description |
|-----------|-------------|
| Hard sync | Key lyric words on beat/action moments |
| Phrase matching | Visual actions match lyric phrasing |
| Beat hit | Camera cuts on drum beats / bass hits |
| Key change sync | Color/mood shift on musical key changes |

## Visual-Music Synchronization Rules

1. **Chorus peaks** must align with the most visually impactful moments
2. **Drum beats / bass hits** should correspond to camera cuts or key actions
3. **Tempo changes** must be reflected in camera movement speed
4. **Emotional curve** field (`building`/`peak`/`release`) guides overall energy
5. Each of the 9 storyboard grids should roughly correspond to 1-2 musical phrases

## Lyrics Table Format (MV Script)

In `mv_script.md`, lyrics are formatted per segment:

```markdown
### 分镜01：Opening
- **时间**：0:00-0:15
- **歌词**：♪ instrumental ♪
- **画面内容**：Scene description
- **镜头**：Wide shot, slow push-in
- **情感基调**：mysterious / serene / energetic
```

## Transition Timing

MV transitions are tied to musical moments:

| Transition Type | Music Moment |
|-----------------|-------------|
| `cut` | Beat hit / lyric change |
| `dissolve` | Phrase transition |
| `match_cut` | Lyric/melody echo |
| `glitch` | Electronic/beat drop |
| `shatter` | Dramatic climax |
