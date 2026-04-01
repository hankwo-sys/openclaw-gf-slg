---
name: openclaw-gf-slg
description: AI Girlfriend system for OpenClaw with image generation. Use when user wants virtual girlfriend interactions like /gf status, /gf kiss, /gf hug, /gf pet, /gf feed, /gf play, /gf sleep, /gf bath, /gf stats. Supports multiple AI image generation backends (MiniMax, OpenAI, Google) with browser fallback when APIs are not configured. Creates an emotionally engaging virtual girlfriend experience with mood, intimacy, and level systems.
---

# openclaw-gf-slg - AI Girlfriend System

Virtual AI girlfriend system with personality, mood tracking, and AI image generation.

## Quick Start

```bash
# Check girlfriend status
python3 skills/openclaw-gf-slg/scripts/girlfriend.py

# Interact
python3 skills/openclaw-gf-slg/scripts/girlfriend.py kiss
```

## Commands

| Command | Description | Effect |
|---------|-------------|--------|
| `/gf` | View status | Display girlfriend info & mood |
| `/gf status` | Detailed status | Full stats panel |
| `/gf feed` | Feed her | +Hunger, +Mood, +Intimacy |
| `/gf pet` | Pet/Head pat | +Mood, +Intimacy (blushes) |
| `/gf play` | Play together | +Mood, +Intimacy, -Energy |
| `/gf sleep` | Sleep together | +Energy, -Fatigue |
| `/gf hug` | Hug | ++Mood, ++Intimacy |
| `/gf kiss` | Kiss | +++Mood, +++Intimacy |
| `/gf bath` | Bath time | +Energy, +Mood |
| `/gf stats` | View profile | Detailed growth stats |

## System Architecture

```
User Input → /gf Command → girlfriend.py → Response + Image
                                     ↓
                              State Storage
                           (memory/nanami/)
```

## State Management

State file: `memory/nanami/girlfriend.json`

```json
{
  "girlfriend": {
    "name": "奈奈美",
    "stats": {
      "mood": 0-100,
      "hunger": 0-100,
      "energy": 0-100,
      "intimacy": 0-1000,
      "fatigue": 0-100
    },
    "total_interactions": 0
  }
}
```

## Image Generation

### Priority Order

1. **API (if configured)**: MiniMax → OpenAI → Google Gemini
2. **Browser Fallback**: Use browser tool to access Gemini web interface

### Environment Variables

```bash
# Image API Configuration
export GF_IMAGE_API=minimax  # minimax, openai, google
export GF_IMAGE_API_KEY=your_api_key_here
```

### Scene Prompts

| Scene | Prompt Theme |
|-------|--------------|
| status | Elegant standing, soft smile |
| feed | Eating, cheeks puffed |
| pet | Blushing, shy, ears red |
| play | Playful, energetic |
| sleep | Sleepy, pajamas |
| hug | Cuddling, content |
| kiss | Eyes closed, romantic |
| bath | Towel, wet hair |

## Level System

| Level | Intimacy | Title |
|-------|----------|-------|
| LV1 | 0-99 | Just Met |
| LV2 | 100-299 | Good Impression |
| LV3 | 300-599 | Like |
| LV4 | 600-999 | Lovers |
| LV5 | 1000+ | Soulmates |

## Browser Image Generation (Fallback)

When no API is configured:

1. Open Gemini: `browser(action=open, url="https://gemini.google.com")`
2. Type prompt from scene
3. Wait for generation
4. Screenshot or download image
5. Save to `memory/nanami/`

## Integration with OpenClaw

The skill integrates with OpenClaw's:
- **memory system**: Stores girlfriend state
- **browser tool**: Falls back to Gemini web interface
- **image generation**: When APIs are configured

## Configuration Files

- `skills/openclaw-gf-slg/scripts/girlfriend.py` - Main system
- `skills/openclaw-gf-slg/scripts/` - Script directory
- `memory/nanami/girlfriend.json` - State storage
- `memory/nanami/nanami_*.png` - Generated images

## Customization

To customize the girlfriend:

1. Edit `NANAMI` dict in `girlfriend.py`:
   - `name`: Chinese name
   - `name_en`: English name
   - `race`: Asian/Caucasian/etc
   - `style`: Sexy/Cute/Elegant/etc
   - `personality`: List of traits

2. Edit `RESPONSES` dict for custom dialogue

3. Edit `EXPRESSION_PROMPTS` for image generation

## Troubleshooting

**State not saving?**
- Check `memory/nanami/` directory exists
- Check write permissions

**Image generation fails?**
- Set `GF_IMAGE_API_KEY` environment variable
- Or use browser fallback method

**Commands not working?**
- Ensure Python path includes skill scripts
- Check command syntax: `/gf` not `/gfcommand`
