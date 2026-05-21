# Short Drama Production Skill

A Claude Code skill for end-to-end short drama production: script → media generation → video submission.

## Overview

This skill orchestrates the complete workflow for creating short dramas (短剧) using AI-generated content:

```
Phase 1 (Script)  →  Phase 2 (Media)  →  Phase 3 (Submit)
produce-anime         generate-media      submit-anime-project
   (script)             (images/video)        (batch submit)
```

## Features

- **Script Generation**: Generate complete 25-episode story arcs with character/scene/prop designs
- **Media Generation**: Create reference images and storyboard panels via MiniMax API
- **Video Submission**: Batch submit video generation tasks and poll for completion

## Project Structure

```
.claude/skills/
├── shortdrama/           # Main orchestrator skill
├── produce-anime/        # Script generation
├── generate-media/      # Media generation
└── submit-anime-project/ # Video submission

projects/                # User project data (gitignored)
```

## Prerequisites

1. Claude Code installed
2. MiniMax API key (configured in `.config/api_keys.json`)

## Usage

Start a new short drama project:

```
/shortdrama
```

Follow the interactive prompts to:
1. Define project name and genre
2. Select visual style
3. Generate script and media
4. Submit for video generation

## Visual Styles

Supported styles include:
- Cyberpunk Neon
- 东方美学 (Chinese Ink Wash)
- 日漫风格 (Anime)
- 写实影视 (Cinematic)

## Documentation

- [MiniMax Platform Docs](https://platform.minimax.io/docs)
- Skill documentation in each `.claude/skills/<skill>/` directory

## License

MIT