# openclaw-gf-slg - AI Girlfriend System for OpenClaw

An AI girlfriend system for [OpenClaw](https://github.com/openclaw/openclaw) with image generation support.

## Features

- 💕 Virtual girlfriend with personality and mood tracking
- 😘 Interactive commands: kiss, hug, pet, feed, play, sleep
- 🖼️ AI image generation with multiple backend support
- 📊 Level and intimacy system
- 🔄 Browser fallback for image generation

## Installation

1. Copy the `openclaw-gf-slg` folder to your OpenClaw skills directory:
   ```bash
   cp -r openclaw-gf-slg ~/.openclaw/workspace/skills/
   ```

2. Make the script executable:
   ```bash
   chmod +x ~/.openclaw/workspace/skills/openclaw-gf-slg/scripts/girlfriend.py
   ```

## Commands

| Command | Description |
|---------|-------------|
| `/gf` | View girlfriend status |
| `/gf status` | Detailed status |
| `/gf feed` | Feed her |
| `/gf pet` | Pet/Head pat |
| `/gf play` | Play together |
| `/gf sleep` | Sleep together |
| `/gf hug` | Hug |
| `/gf kiss` | Kiss |
| `/gf bath` | Bath time |
| `/gf stats` | View profile |

## Image Generation Setup

### Option 1: API Configuration (Recommended)

Set environment variables:

```bash
# MiniMax (recommended)
export GF_IMAGE_API=minimax
export GF_IMAGE_API_KEY=your_minimax_api_key

# Or OpenAI
export GF_IMAGE_API=openai
export GF_IMAGE_API_KEY=your_openai_api_key
```

### Option 2: Browser Fallback

If no API is configured, the system will use the browser to access Gemini web interface for image generation.

## Configuration

Edit `scripts/girlfriend.py` to customize:

- `NANAMI` dict: Name, appearance, personality
- `RESPONSES` dict: Custom dialogue
- `EXPRESSION_PROMPTS`: Image generation prompts for each scene

## Level System

| Level | Intimacy | Title |
|-------|----------|-------|
| LV1 | 0-99 | Just Met |
| LV2 | 100-299 | Good Impression |
| LV3 | 300-599 | Like |
| LV4 | 600-999 | Lovers |
| LV5 | 1000+ | Soulmates |

## State Storage

State is stored in: `memory/nanami/girlfriend.json`
Generated images: `memory/nanami/nanami_*.png`

## License

MIT

## Contributing

Pull requests welcome!
