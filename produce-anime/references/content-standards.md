# Content Creation Standards

> Part of the `produce-anime` skill.

## Script Requirements

### Story Arc (25 Episodes)

| Episodes | Phase | Purpose |
|----------|-------|---------|
| EP01-03 | Setup | World-building, character introduction, conflict setup |
| EP04-08 | Rising | Escalating conflict, relationship building |
| EP09-15 | Midpoint | Multiple storylines, foreshadowing, tension peaks |
| EP16-20 | Climax | Peak confrontation, revelations, turning points |
| EP21-24 | Falling | Resolution of subplots, emotional payoff |
| EP25 | Finale | Conclusion, emotional resonance |

### Per-Episode Structure

- Each episode = 30 seconds, split into Part A (0:00-0:15) and Part B (0:15-0:30)
- Part A: setup / development
- Part B: climax / twist / hook for next episode
- Every episode must end with a hook (suspense or emotional beat)

### Dialogue Rules

| Rule | Description |
|------|-------------|
| Language | All Chinese (Simplified) |
| Style | Concise, character-appropriate (≤15 characters per line recommended) |
| Subtitles | **Never add** — dialogue conveyed through voiceover/dubbing |
| Lines per episode | 3-6 total (1-3 per part) |
| Format | Use 「」brackets for dialogue lines |

### Visual Style Rules

- Inject `prompt_suffix` from `visual_styles.json` into ALL AI image prompts
- 10 preset styles available in `.config/visual_styles.json`
- Style selection via user clarification before generation
- User can specify by name, ID, or Chinese name

## 9-Grid Storyboard Requirements

| Rule | Description |
|------|-------------|
| Layout | 3×3, 16:9 per cell, 15s total |
| Grid duration | ~1.67s per grid |
| Storyboard count | 18 grids per episode (9 per part) |
| Visual continuity | Adjacent grids must have visual/logical flow |
| Required per grid | Scene description, camera type/movement/angle, dialogue, atmosphere |
| AI image prompt | English, include composition, lighting, mood, character details |

## Character Design Rules

| Rule | Description |
|------|-------------|
| Character count | 2-5 main characters typical |
| Per character | Name, age, appearance, clothing, personality, backstory, role arc |
| AI prompt | English prompt for character-consistency reference images |
| Multi-episode | Only design characters appearing in 3+ episodes |

## Scene Design Rules

| Rule | Description |
|------|-------------|
| Scene count | 3-6 core scenes typical |
| Per scene | ID, description, key visual elements, AI prompt |
| AI prompt | English, include lighting, color palette, atmosphere |
| Selection criteria | Only scenes appearing in 3+ episodes need reference images |

## Prop Design Rules

| Rule | Description |
|------|-------------|
| Prop count | 2-5 significant props typical |
| Per prop | ID, description, narrative significance, AI prompt |
| Selection criteria | Only narratively significant props (not daily objects) |

## Numbering Rules

- Project: `DM-XXX` (001-999)
- Video: `{project_id}-EP{nn}-{A|B}`
- Scene: `scene_XX`
- Prop: `prop_XX`
