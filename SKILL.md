---
name: openclaw-gf-slg
description: AI Girlfriend system for OpenClaw with image generation. Use when user wants virtual girlfriend interactions like /gf status, /gf kiss, /gf hug, /gf pet, /gf feed, /gf play, /gf sleep, /gf bath, /gf stats. Supports multiple AI image generation backends (MiniMax, OpenAI, Google) with browser fallback when APIs are not configured. Creates an emotionally engaging virtual girlfriend experience with mood, intimacy, and level systems.
---

# openclaw-gf-SLG - AI Girlfriend System

## First-Time Setup (On Install)

When the skill is first used, ask the user these questions:

```
💕 歡迎來到 AI Girlfriend 系統！

在開始之前，讓我了解一下你的喜好～

1️⃣ 女友風格：
   A. 蘿莉 (Lolita) - 嬌小可愛
   B. 御姐 (Mature) - 成熟風韻
   C. 清純 (Pure) - 清純甜美
   D. 性感 (Sexy) - 嫵媚動人

2️⃣ 名字：叫什麼？（輸入名字）

3️⃣ 種族：
   A. 亞洲
   B. 歐美
   C. 混血

請回覆，例如：「A，林小雨，A」
```

Wait for user response, then create the girlfriend with those settings.

## Quick Start

```bash
# Check girlfriend status
python3 skills/openclaw-gf-slg/scripts/girlfriend.py

# Interact
python3 skills/openclaw-gf-SLG/scripts/girlfriend.py kiss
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
    "name": "用戶選擇的名字",
    "name_en": "English name",
    "style": "Lolita|Mature|Pure|Sexy",
    "race": "Asian|Western|Mixed",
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
# Options: qwen (recommended for Chinese), minimax, openai, google
export GF_IMAGE_API=qwen  # qwen, minimax, openai, google
export GF_IMAGE_API_KEY=your_api_key_here
```

#### Qwen API Setup (Recommended for Chinese)

1. Get API key from [Alibaba Cloud Model Studio](https://help.aliyuncs.com/zh/model-studio/)
2. Use `qwen-image-plus` or `qwen-image` model
3. Set `GF_IMAGE_API=qwen` and `GF_IMAGE_API_KEY=your_key`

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

## Style Configurations

### 蘿莉 (Lolita)
- Personality: Shy, cute, dependent
- Appearance: Petite, youthful features, twin tails or short hair
- Dialogue: Higher pitch, more cute expressions

### 御姐 (Mature)
- Personality: Confident, protective, sophisticated
- Appearance: Tall, mature features, elegant posture
- Dialogue: Lower pitch, confident statements

### 清純 (Pure)
- Personality: Innocent, sweet, honest
- Appearance: Natural beauty, simple style, fresh
- Dialogue: Sincere, gentle expressions

### 性感 (Sexy)
- Personality: Confident, seductive, playful
- Appearance: Curvaceous, confident style, smoky eyes
- Dialogue: Flirty, teasing expressions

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

## Customization

The system is customized during first-time setup:
- Style determines personality and appearance
- Name is user-chosen
- Race determines base appearance

Edit `scripts/girlfriend.py` to modify:
- `RESPONSES` dict for custom dialogue
- `EXPRESSION_PROMPTS` for image generation

## Troubleshooting

**First-time setup not working?**
- Ensure all 3 questions are answered
- Format should be: "Style, Name, Race" or "A, Name, A"

**State not saving?**
- Check `memory/nanami/` directory exists
- Check write permissions

**Image generation fails?**
- Set `GF_IMAGE_API_KEY` environment variable
- Or use browser fallback method

**Commands not working?**
- Ensure Python path includes skill scripts
- Check command syntax: `/gf` not `/gfcommand`
