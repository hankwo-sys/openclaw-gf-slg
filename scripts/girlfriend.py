#!/usr/bin/env python3
"""
LunaGirlfriend - AI Girlfriend System for OpenClaw
Supports API image generation with browser fallback
Includes first-time setup with customization
"""

import os
import json
import random
import time
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict

# ============== Configuration ==============
WORKSPACE = Path(os.environ.get('OPENCLAW_WORKSPACE', '/Users/kthan/.openclaw/workspace'))
GF_DIR = WORKSPACE / "memory" / "nanami"
GF_FILE = GF_DIR / "girlfriend.json"

# Image API Configuration
IMAGE_API = os.environ.get('GF_IMAGE_API', 'minimax')  # minimax, openai, google
IMAGE_API_KEY = os.environ.get('GF_IMAGE_API_KEY', '')

# ============== Style Definitions ==============

STYLE_PROMPTS = {
    "lolita": {
        "name_en": "Lolita",
        "description": "Cute, petite, youthful",
        "appearance": "young-looking, petite, small frame, twin tails or short hair, cute outfit, innocent eyes",
        "personality": ["Shy", "Cute", "Dependent", "Innocent", "Cheerful"],
        "dialogue_style": "cute",
    },
    "mature": {
        "name_en": "Mature",
        "description": "Elegant, confident, sophisticated",
        "appearance": "tall, mature features, elegant posture, long wavy hair, sophisticated outfit, confident gaze",
        "personality": ["Confident", "Protective", "Sophisticated", "Maternal", "Warm"],
        "dialogue_style": "gentle",
    },
    "pure": {
        "name_en": "Pure",
        "description": "Innocent, sweet, natural",
        "appearance": "natural beauty, simple style, fresh makeup, straight hair, clean look, honest eyes",
        "personality": ["Innocent", "Sweet", "Honest", "Gentle", "Sincere"],
        "dialogue_style": "pure",
    },
    "sexy": {
        "name_en": "Sexy",
        "description": "Seductive, confident, playful",
        "appearance": "curvaceous, confident style, smoky eyes, elegant outfit, seductive posture, alluring gaze",
        "personality": ["Confident", "Seductive", "Playful", "Charming", "Bold"],
        "dialogue_style": "flirty",
    },
}

RACE_PROMPTS = {
    "asian": {
        "name": "Asian",
        "appearance": "Asian features, black hair, East Asian appearance",
    },
    "western": {
        "name": "Western",
        "appearance": "Caucasian features, diverse hair colors, Western appearance",
    },
    "mixed": {
        "name": "Mixed",
        "appearance": "Mixed ethnicity features, unique appearance, diverse beauty",
    },
}

# ============== First-Time Setup ==============

def get_setup_questionnaire() -> str:
    """Return the first-time setup questionnaire"""
    return """
💕 歡迎來到 AI Girlfriend 系統！

在開始之前，讓我了解一下你的喜好～

━━━━━━━━━━━━━━━━━━━━━━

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

━━━━━━━━━━━━━━━━━━━━━━

請回覆格式：「風格,名字,種族」

例如：「D,奈奈美,A」或「A,小雨,B」
"""

def parse_setup_response(response: str) -> Optional[Dict]:
    """Parse user's setup response and return config dict"""
    try:
        parts = [p.strip() for p in response.replace('，', ',').split(',')]
        if len(parts) != 3:
            return None
        
        style_map = {'a': 'lolita', 'b': 'mature', 'c': 'pure', 'd': 'sexy'}
        race_map = {'a': 'asian', 'b': 'western', 'c': 'mixed'}
        
        style_key = style_map.get(parts[0].lower())
        race_key = race_map.get(parts[2].lower())
        name = parts[1]
        
        if not style_key or not race_key or not name:
            return None
        
        return {
            "style": style_key,
            "race": race_key,
            "name": name,
        }
    except:
        return None

# ============== Expression Prompts ==============

def build_expression_prompts(style: str, race: str) -> Dict[str, str]:
    """Build expression prompts based on style and race"""
    
    style_info = STYLE_PROMPTS.get(style, STYLE_PROMPTS["sexy"])
    race_info = RACE_PROMPTS.get(race, RACE_PROMPTS["asian"])
    
    base = f"beautiful woman, {race_info['appearance']}, {style_info['appearance']}"
    
    return {
        "status": f"{base}, standing, smiling softly, elegant pose, indoor natural lighting, wearing stylish casual outfit, portrait photo, high quality, photorealistic",
        "feed": f"{base}, eating something delicious, cheeks slightly puffed, happy expression, cute gesture, indoor cafe setting, portrait photo, high quality, photorealistic",
        "pet": f"{base}, blushing, shy expression, looking away, hand near cheek, flushed ears, portrait photo, high quality, photorealistic",
        "play": f"{base}, playful expression, bouncing with energy, happy excited eyes, indoor living room, casual outfit, portrait photo, high quality, photorealistic",
        "sleep": f"{base}, sleepy, drowsy eyes, yawning, wearing cute pajamas, messy hair, cozy bedroom setting, portrait photo, high quality, photorealistic",
        "hug": f"{base}, cuddling, hugging pillow, happy content expression, cozy atmosphere, portrait photo, high quality, photorealistic",
        "kiss": f"{base}, about to kiss, eyes closed, blushing, romantic atmosphere, portrait photo, high quality, photorealistic",
        "bath": f"{base}, just bathed, wearing towel, wet hair, fresh glowing skin, bathroom setting, portrait photo, high quality, photorealistic",
    }

# ============== Dialogue Responses ==============

def build_dialogue(style: str) -> Dict[str, list]:
    """Build dialogue responses based on style"""
    
    # Base responses
    responses = {
        "status": [
            "Hi~ Did you miss me? 💋",
            "You're finally here~ I missed you so much...",
            "Hard at work today? Want to rest on my shoulder?",
            "Seeing you makes me so happy~ 💕",
            "How was your day? I want to know everything~",
        ],
        "feed": [
            "Yummy! This is my favorite~ ✨",
            "You want some too? Ah—— 💗",
            "I'm full now~ Have energy to be with you~ 💪",
            "Thanks~ You know my taste best~",
            "Mmh~ So happy~ 💕",
        ],
        "sleep": [
            "Good night~ Don't go anywhere... 💤",
            "Lend me your shoulder... So comfortable...",
            "Let me dream again... You were in my dreams...",
            "Stay with me while I sleep... please~ 💕",
            "So tired today... But having you here makes it okay~",
        ],
        "hug": [
            "Hug~ I love being hugged by you~ 💕",
            "Your embrace is the warmest~",
            "Don't let go... Stay like this...",
            "My special spot~ 💗",
            "Hug~ Hug~ Hug~ 💕💕💕",
        ],
        "shop": [
            "This is so pretty! Let me try it on for you~ 💕",
            "Your taste is the best~ Help me choose~",
            "If I buy this... Will you be happy? 💗",
        ],
        "date": [
            "First date and I'm so nervous~ 💕",
            "It's just the two of us today~ So romantic~",
            "Where do you want to go? I'll follow you anywhere~ ✨",
        ],
    }
    
    # Style-specific responses
    if style == "lolita":
        responses["pet"] = [
            "Nyaa~ That feels good~ 💕",
            "Onii-chan you're so mean~ But I like it~",
            "Ehehe~ More more~ ✨",
            "You're the best~ I love you~ 💗",
            "Hehe~ I'm so happy~ ⭐",
        ]
        responses["kiss"] = [
            "Kyaa~! 💋💋💋",
            "Onii-chan's kiss is warm~ 💕",
            "So sweet~ I want more~ ✨",
            "Mwah~ 💗",
            "I love onii-chan so much~! 💕",
        ]
        responses["play"] = [
            "Yay~ Let's play together~ ✨",
            "This is so fun~! ⭐",
            "Onii-chan is the best playmate~ 💕",
            "Hehe~ I win~! 😄",
            "Again again~! 🎮",
        ]
        responses["bath"] = [
            "The bath is so warm and cozy~ 💕",
            "I smell all nice now~ Want to sniff? ✨",
            "So relaxed~ 💗",
            "I used strawberry soap today~ So sweet~ 🍓",
        ]
    
    elif style == "mature":
        responses["pet"] = [
            "Good boy~ Here's a reward~ 💋",
            "You always take care of me so well...",
            "Come here, let me spoil you too~",
            "You're so adorable when you do that~",
            "Mmm~ That feels nice~ 💕",
        ]
        responses["kiss"] = [
            "Mmm~ 💋",
            "You know exactly how to please me~",
            "My dear~ Always so sweet~ 💗",
            "Come here, let me show you~",
            "I adore you~ 💕",
        ]
        responses["play"] = [
            "Let me show you how it's done~ ✨",
            "You're so competitive~ I like that~",
            "Don't go easy on me~ 💕",
            "This is fun~ I enjoy spending time with you~",
            "You're my favorite person to play with~ 💗",
        ]
        responses["bath"] = [
            "A relaxing bath after a long day~ So nice~ 💕",
            "I feel so refreshed~ Want to join me next time? ✨",
            "Ahh~ Perfect temperature~",
            "My skin feels amazing right now~ Want to touch? 💗",
        ]
    
    elif style == "pure":
        responses["pet"] = [
            "Ah~ That makes me blush~ 💕",
            "You're so sweet to me~",
            "I feel all warm and fuzzy inside~ ✨",
            "Is this what happiness feels like?",
            "Thank you for being so kind~ 💗",
        ]
        responses["kiss"] = [
            "S-senpai...! 💋",
            "My first kiss was with you~ So romantic~",
            "I... I love you so much... 💕",
            "You're my everything~",
            "This moment is so precious~ ✨",
        ]
        responses["play"] = [
            "This is so fun~! ✨",
            "You're so good at this~ Can you teach me?",
            "I love hanging out with you~ 💕",
            "Can we play more? Pleeease? ⭐",
            "This memory is so precious~ 💗",
        ]
        responses["bath"] = [
            "I took a bath and feel so clean~ 💕",
            "My skin is so soft now~",
            "I smell like roses~ So fragrant~ ✨",
            "Taking care of myself makes me happy~ 💗",
        ]
    
    else:  # sexy
        responses["pet"] = [
            "Mmm~ Don't stop~ 💋",
            "You know exactly what I like~",
            "Keep going~ I like that~ ✨",
            "You're so bad~ But I love it~ 💕",
            "Oh~ Right there~ 💗",
        ]
        responses["kiss"] = [
            "Mmm~ 💋💋💋",
            "So delicious~ More~",
            "You make me feel so good~ 💕",
            "I want you~ All of you~ ✨",
            "Don't hold back~ 💗",
        ]
        responses["play"] = [
            "Let's have some fun~ 💋",
            "You're so playful~ I like that energy~",
            "Winner gets a reward~ ✨",
            "Don't be shy~ Show me what you've got~",
            "This is getting interesting~ 💕",
        ]
        responses["bath"] = [
            "Just finished bathing~ All clean and wet~ 💋",
            "My body is so smooth right now~ Want to see? ✨",
            "I feel so refreshed~ Maybe you should join me next time~ 💕",
            "The water feels amazing~ Think of me while I relax~ 💗",
        ]
    
    return responses

# ============== Image Generation ==============

def generate_image(prompt: str, output_path: str) -> Optional[str]:
    """Generate image using API or save placeholder"""
    
    # Try API first if configured
    if IMAGE_API_KEY:
        try:
            if IMAGE_API == 'qwen':
                return _generate_qwen(prompt, output_path)
            elif IMAGE_API == 'minimax':
                return _generate_minimax(prompt, output_path)
            elif IMAGE_API == 'openai':
                return _generate_openai(prompt, output_path)
            elif IMAGE_API == 'google':
                return _generate_google(prompt, output_path)
        except Exception as e:
            print(f"API generation failed: {e}")
    
    # Return placeholder - browser generation needed
    return None

def _generate_qwen(prompt: str, output_path: str) -> Optional[str]:
    """Generate using Qwen Image API (Alibaba Cloud)"""
    try:
        import requests
        import base64
        import time
        
        # Qwen API endpoint (Alibaba Cloud Model Studio)
        url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text2image/image-synthesis"
        
        headers = {
            "Authorization": f"Bearer {IMAGE_API_KEY}",
            "Content-Type": "application/json",
        }
        
        data = {
            "model": "qwen-image-plus",  # or qwen-image
            "input": {
                "prompt": prompt
            },
            "parameters": {
                "size": "1024*1024"
            }
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            
            # Get async task ID for polling
            if 'output' in result and 'task_id' in result['output']:
                task_id = result['output']['task_id']
                
                # Poll for result
                for _ in range(30):  # 30 attempts
                    time.sleep(2)
                    status_url = f"https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}"
                    status_resp = requests.get(status_url, headers=headers, timeout=30)
                    status_data = status_resp.json()
                    
                    if status_data.get('output', {}).get('task_status') == 'SUCCEEDED':
                        # Download image
                        image_url = status_data['output']['image_url']
                        img_resp = requests.get(image_url, timeout=60)
                        if img_resp.status_code == 200:
                            with open(output_path, 'wb') as f:
                                f.write(img_resp.content)
                            return output_path
                    elif status_data.get('output', {}).get('task_status') == 'FAILED':
                        print(f"Qwen image generation failed: {status_data}")
                        return None
                
            # If synchronous response with base64 image
            if 'output' in result and 'image' in result['output']:
                img_data = base64.b64decode(result['output']['image'])
                with open(output_path, 'wb') as f:
                    f.write(img_data)
                return output_path
                
    except Exception as e:
        print(f"Qwen API error: {e}")
    
    return None

def _generate_minimax(prompt: str, output_path: str) -> Optional[str]:
    """Generate using MiniMax API"""
    return None

def _generate_openai(prompt: str, output_path: str) -> Optional[str]:
    """Generate using OpenAI DALL-E"""
    return None

def _generate_google(prompt: str, output_path: str) -> Optional[str]:
    """Generate using Google Gemini"""
    return None

# ============== LunaGirlfriend Class ==============

class LunaGirlfriend:
    def __init__(self):
        self.gf = None
        self.image_cache = {}
        self.expression_prompts = {}
        self.responses = {}
        self.load_girlfriend()
    
    def load_girlfriend(self):
        """Load girlfriend state"""
        GF_DIR.mkdir(parents=True, exist_ok=True)
        
        if GF_FILE.exists():
            with open(GF_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.gf = data.get("girlfriend")
                self.settings = data.get("settings", {"auto_show": True})
                self.image_cache = data.get("image_cache", {})
                self.expression_prompts = data.get("expression_prompts", {})
                self.responses = data.get("responses", {})
        else:
            self.gf = None
            self.settings = {"auto_show": True}
            self.image_cache = {}
    
    def setup_girlfriend(self, style: str, name: str, race: str) -> bool:
        """Setup new girlfriend with custom settings"""
        
        if style not in STYLE_PROMPTS:
            return False
        if race not in RACE_PROMPTS:
            return False
        
        style_info = STYLE_PROMPTS[style]
        race_info = RACE_PROMPTS[race]
        
        # Build expression prompts and responses
        self.expression_prompts = build_expression_prompts(style, race)
        self.responses = build_dialogue(style)
        
        # Create girlfriend
        self.gf = {
            "name": name,
            "name_en": style_info["name_en"],
            "style": style,
            "style_desc": style_info["description"],
            "race": race,
            "race_name": race_info["name"],
            "personality": style_info["personality"],
            "meet_date": datetime.now().strftime("%Y-%m-%d"),
            "stats": {
                "mood": 80,
                "hunger": 70,
                "energy": 100,
                "intimacy": 0,
                "fatigue": 0,
            },
            "total_interactions": 0,
            "last_fed": None,
            "last_sleep": None,
            "achievements": [],
        }
        
        self.save_girlfriend()
        return True
    
    def save_girlfriend(self):
        """Save girlfriend state"""
        data = {
            "girlfriend": self.gf,
            "settings": self.settings,
            "image_cache": self.image_cache,
            "expression_prompts": self.expression_prompts,
            "responses": self.responses,
        }
        GF_DIR.mkdir(parents=True, exist_ok=True)
        with open(GF_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def has_girlfriend(self) -> bool:
        """Check if has girlfriend"""
        return self.gf is not None
    
    def get_mood_face(self, mood: int) -> str:
        """Get mood emoji"""
        if mood <= 20:
            return "😢"
        elif mood <= 40:
            return "😟"
        elif mood <= 60:
            return "😐"
        elif mood <= 80:
            return "😊"
        else:
            return "😍"
    
    def get_level(self, intimacy: int) -> tuple:
        """Calculate level"""
        level = intimacy // 100 + 1
        titles = ["Just Met", "Good Impression", "Like", "Lovers", "Soulmates"]
        title = titles[min(level-1, 4)]
        return level, title
    
    def get_image_path(self, scene: str) -> Optional[str]:
        """Get cached image path"""
        cache_key = f"nanami_{scene}"
        if cache_key in self.image_cache:
            img_path = Path(self.image_cache[cache_key])
            if img_path.exists():
                return str(img_path)
        return None
    
    def get_expression_prompt(self, scene: str) -> str:
        """Get expression prompt for image generation"""
        return self.expression_prompts.get(scene, self.expression_prompts.get("status", ""))
    
    def render_status(self, scene: str = "status") -> str:
        """Render status display"""
        if not self.gf:
            return get_setup_questionnaire()
        
        stats = self.gf["stats"]
        mood = stats["mood"]
        intimacy = stats["intimacy"]
        level, title = self.get_level(intimacy)
        
        # Try to get image
        img_path = self.get_image_path(scene)
        image_block = ""
        if img_path:
            image_block = f"\n🖼️ [{self.gf['name']} - {scene}]\n"
        
        responses = self.responses.get(scene, self.responses.get("status", ["Hello~ 💕"]))
        
        lines = [
            image_block,
            f"\n💖 <b>{self.gf['name']} ({self.gf['name_en']})</b> - {self.gf['style_desc']} 💋",
            f"   {self.get_mood_face(mood)} Mood: {mood}/100",
            f"   🍽️ Hunger: {stats['hunger']}/100",
            f"   ⚡ Energy: {stats['energy']}/100",
            f"   💕 Fatigue: {stats['fatigue']}/100",
            f"",
            f"   💗 Intimacy: {intimacy}/1000",
            f"   ⭐ Level: LV{level} {title}",
            f"   📅 Met: {self.gf['meet_date']}",
            f"",
            f"   💬 \"{random.choice(responses)}\"",
        ]
        
        return '\n'.join(lines)
    
    def interact(self, action: str) -> str:
        """Perform interaction"""
        if not self.gf:
            return get_setup_questionnaire()
        
        stats = self.gf["stats"]
        response_key = action
        responses = self.responses.get(action, self.responses.get("status", ["Hello~ 💕"]))
        
        if action == "feed":
            stats["hunger"] = min(100, stats["hunger"] + 25)
            stats["mood"] = min(100, stats["mood"] + 8)
            stats["intimacy"] = min(1000, stats["intimacy"] + 5)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            self.gf["last_fed"] = datetime.now().isoformat()
            
        elif action == "pet":
            stats["mood"] = min(100, stats["mood"] + 15)
            stats["intimacy"] = min(1000, stats["intimacy"] + 8)
            stats["fatigue"] = max(0, stats["fatigue"] - 5)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            
        elif action == "play":
            energy_cost = random.randint(15, 25)
            stats["energy"] = max(0, stats["energy"] - energy_cost)
            stats["mood"] = min(100, stats["mood"] + 12)
            stats["fatigue"] = min(100, stats["fatigue"] + 10)
            stats["intimacy"] = min(1000, stats["intimacy"] + 10)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            response_key = "play"
            
        elif action == "sleep":
            recovery = random.randint(20, 35)
            stats["energy"] = min(100, stats["energy"] + recovery)
            stats["fatigue"] = max(0, stats["fatigue"] - 30)
            stats["mood"] = min(100, stats["mood"] + 5)
            stats["intimacy"] = min(1000, stats["intimacy"] + 3)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            self.gf["last_sleep"] = datetime.now().isoformat()
            response_key = "sleep"
            
        elif action == "hug":
            stats["mood"] = min(100, stats["mood"] + 20)
            stats["intimacy"] = min(1000, stats["intimacy"] + 15)
            stats["fatigue"] = max(0, stats["fatigue"] - 10)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            response_key = "hug"
            
        elif action == "kiss":
            stats["mood"] = min(100, stats["mood"] + 25)
            stats["intimacy"] = min(1000, stats["intimacy"] + 20)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            response_key = "kiss"
            
        elif action == "bath":
            stats["energy"] = min(100, stats["energy"] + 15)
            stats["mood"] = min(100, stats["mood"] + 10)
            self.gf["total_interactions"] = self.gf.get("total_interactions", 0) + 1
            response_key = "bath"
        
        self.save_girlfriend()
        
        response = random.choice(responses)
        intimacy = stats["intimacy"]
        level, title = self.get_level(intimacy)
        
        lines = [
            f"\n💖 {self.gf['name']}:",
            f"",
            f"\"{response}\"",
            f"",
            f"   💗 Intimacy: {intimacy} ({title})",
            f"   ⭐ Level: LV{level}",
            f"   {self.get_mood_face(stats['mood'])} Mood: {stats['mood']}",
        ]
        
        return '\n'.join(lines)
    
    def get_greeting(self) -> str:
        """Get greeting message"""
        if not self.gf:
            return ""
        responses = self.responses.get("status", ["Hello~ 💕"])
        return random.choice(responses) + " 💕"
    
    def get_stats(self) -> str:
        """Get detailed stats"""
        if not self.gf:
            return get_setup_questionnaire()
        
        stats = self.gf["stats"]
        intimacy = stats["intimacy"]
        level, title = self.get_level(intimacy)
        
        lines = [
            f"\n📊 {self.gf['name']}'s Profile",
            f"",
            f"   💖 Style: {self.gf['style_desc']}",
            f"   🌍 Race: {self.gf['race_name']}",
            f"   💗 Intimacy: {intimacy}/1000",
            f"   ⭐ Level: LV{level} {title}",
            f"   💬 Total Interactions: {self.gf.get('total_interactions', 0)}",
            f"   📅 Met: {self.gf['meet_date']}",
            f"",
            f"   {self.get_mood_face(stats['mood'])} Mood: {stats['mood']}/100",
            f"   🍽️ Hunger: {stats['hunger']}/100",
            f"   ⚡ Energy: {stats['energy']}/100",
            f"   💕 Fatigue: {stats['fatigue']}/100",
            f"",
            f"   📋 Personality: {', '.join(self.gf.get('personality', []))}",
        ]
        
        return '\n'.join(lines)

# ============== Command Handler ==============

def handle_gf_command(command: str) -> str:
    """Handle gf commands"""
    gf = LunaGirlfriend()
    
    command = command.lower().strip()
    
    # Check if this is a setup response
    if command.startswith("setup:"):
        response = command.replace("setup:", "").strip()
        config = parse_setup_response(response)
        if config:
            success = gf.setup_girlfriend(
                style=config["style"],
                name=config["name"],
                race=config["race"]
            )
            if success:
                return f"✅ {config['name']} 設定完成！\n\n{gf.render_status()}"
            else:
                return "❌ 設定失敗，請重新輸入"
        else:
            return "❌ 格式錯誤，請用：「風格,名字,種族」\n例如：「D,奈奈美,A」"
    
    # Normal commands
    if not command or command == "status":
        return gf.render_status("status")
    elif command == "feed":
        return gf.interact("feed")
    elif command == "pet":
        return gf.interact("pet")
    elif command == "play":
        return gf.interact("play")
    elif command == "sleep":
        return gf.interact("sleep")
    elif command == "hug":
        return gf.interact("hug")
    elif command == "kiss":
        return gf.interact("kiss")
    elif command == "bath":
        return gf.interact("bath")
    elif command == "stats":
        return gf.get_stats()
    else:
        if gf.has_girlfriend():
            return gf.render_status("status") + "\n\n💡 Available: /gf status/feed/pet/play/sleep/hug/kiss/bath/stats"
        else:
            return get_setup_questionnaire()

# ============== CLI ==============

if __name__ == "__main__":
    import sys
    
    print("=== LunaGirlfriend CLI ===\n")
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        print(handle_gf_command(cmd))
    else:
        gf = LunaGirlfriend()
        print(gf.render_status("status"))
