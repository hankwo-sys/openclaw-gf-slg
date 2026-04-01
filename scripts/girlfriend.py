#!/usr/bin/env python3
"""
LunaGirlfriend - AI Girlfriend System for OpenClaw
Supports API image generation with browser fallback
"""

import os
import json
import random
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

# ============== Girlfriend Definition ==============

NANAMI = {
    "name": "奈奈美",
    "name_en": "Nanami",
    "race": "Asian",
    "style": "Sexy",
    "age": "Mid 20s",
    "height": "168cm",
    "personality": ["Clingy", "Shy", "Affectionate", "Fashionable", "Emotional"],
    "interests": ["Fashion", "Beauty", "Spoiling", "Cooking"],
    "base_prompt": "beautiful Asian woman, long black hair, elegant style, Nanami, 20s",
}

# Expression prompts for image generation
EXPRESSION_PROMPTS = {
    "status": f"{NANAMI['base_prompt']}, standing, smiling softly, elegant pose, indoor natural lighting, wearing stylish casual outfit, beautiful Asian woman portrait, high quality, photorealistic",
    "feed": f"{NANAMI['base_prompt']}, eating something delicious, cheeks slightly puffed, happy expression, cute gesture, indoor cafe setting, beautiful Asian woman portrait, high quality, photorealistic",
    "pet": f"{NANAMI['base_prompt']}, blushing, shy expression, looking away, hand near cheek, flushed ears, beautiful Asian woman portrait, high quality, photorealistic",
    "play": f"{NANAMI['base_prompt']}, playful expression, bouncing with energy, happy excited eyes, indoor living room, casual outfit, beautiful Asian woman portrait, high quality, photorealistic",
    "sleep": f"{NANAMI['base_prompt']}, sleepy, drowsy eyes, yawning, wearing cute pajamas, messy hair, cozy bedroom setting, beautiful Asian woman portrait, high quality, photorealistic",
    "hug": f"{NANAMI['base_prompt']}, cuddling, hugging pillow, happy content expression, cozy atmosphere, beautiful Asian woman portrait, high quality, photorealistic",
    "kiss": f"{NANAMI['base_prompt']}, about to kiss, eyes closed, blushing, romantic atmosphere, beautiful Asian woman portrait, high quality, photorealistic",
    "bath": f"{NANAMI['base_prompt']}, just bathed, wearing towel, wet hair, fresh glowing skin, bathroom setting, beautiful Asian woman portrait, high quality, photorealistic",
}

# Random responses
RESPONSES = {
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
    "pet": [
        "Mmm~ Don't do that... I'll get shy... 💕",
        "If you keep doing that I won't talk to you... (but I'm so happy)",
        "You always do this... My heart can't take it anymore...",
        "Head pats... So comfortable... Pet me more~",
        "Mmph... I'm not a kid anymore... but I like it... 💕",
    ],
    "play": [
        "So fun! Let's play again~ ⭐",
        "You're my favorite playmate! ✨",
        "Tired from playing... but so happy~",
        "First time having this much fun~ 💕",
        "You let me win on purpose right? Naughty~ 😘",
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
    "kiss": [
        "Mmm... 💋💋💋",
        "I love you the most~ 💕",
        "This... I want more... 💗",
        "My heart is beating so fast... Can you feel it?",
        "I love you~ 💕",
    ],
    "bath": [
        "Just finished bathing... My skin feels so smooth~",
        "I'm all clean and fragrant now... Want to smell? 😏",
        "Taking a bath was so refreshing~ Want to lie down...",
        "I put on new perfume today... Does it smell good? 💕",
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

# Mood faces
MOOD_FACES = {
    (0, 20): "😢",
    (21, 40): "😟",
    (41, 60): "😐",
    (61, 80): "😊",
    (81, 100): "😍",
}

# ============== Image Generation ==============

def generate_image(prompt: str, output_path: str) -> Optional[str]:
    """Generate image using API or save placeholder"""
    
    # Try API first if configured
    if IMAGE_API_KEY:
        try:
            if IMAGE_API == 'minimax':
                return _generate_minimax(prompt, output_path)
            elif IMAGE_API == 'openai':
                return _generate_openai(prompt, output_path)
            elif IMAGE_API == 'google':
                return _generate_google(prompt, output_path)
        except Exception as e:
            print(f"API generation failed: {e}")
    
    # Return placeholder - browser generation needed
    return None

def _generate_minimax(prompt: str, output_path: str) -> Optional[str]:
    """Generate using MiniMax API"""
    # Implementation placeholder - requires API setup
    return None

def _generate_openai(prompt: str, output_path: str) -> Optional[str]:
    """Generate using OpenAI DALL-E"""
    # Implementation placeholder - requires API setup
    return None

def _generate_google(prompt: str, output_path: str) -> Optional[str]:
    """Generate using Google Gemini"""
    # Implementation placeholder - requires API setup
    return None

# ============== LunaGirlfriend Class ==============

class LunaGirlfriend:
    def __init__(self):
        self.gf = None
        self.image_cache = {}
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
        else:
            # Initialize new girlfriend
            self.gf = {
                "name": NANAMI["name"],
                "name_en": NANAMI["name_en"],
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
            self.settings = {"auto_show": True}
            self.image_cache = {}
            self.save_girlfriend()
    
    def save_girlfriend(self):
        """Save girlfriend state"""
        data = {
            "girlfriend": self.gf,
            "settings": self.settings,
            "image_cache": self.image_cache,
        }
        GF_DIR.mkdir(parents=True, exist_ok=True)
        with open(GF_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def has_girlfriend(self) -> bool:
        """Check if has girlfriend"""
        return self.gf is not None
    
    def get_mood_face(self, mood: int) -> str:
        """Get mood emoji"""
        for (low, high), face in MOOD_FACES.items():
            if low <= mood <= high:
                return face
        return "😐"
    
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
    
    def render_status(self, scene: str = "status") -> str:
        """Render status display"""
        if not self.gf:
            return "You don't have a girlfriend yet~ Use /gf to get Nanami! 💕"
        
        stats = self.gf["stats"]
        mood = stats["mood"]
        intimacy = stats["intimacy"]
        level, title = self.get_level(intimacy)
        
        # Try to get image
        img_path = self.get_image_path(scene)
        image_block = ""
        if img_path:
            image_block = f"\n🖼️ [Nanami - {scene}]\n"
        
        lines = [
            image_block,
            f"\n💖 <b>{NANAMI['name']} ({NANAMI['name_en']})</b> - {NANAMI['style']} Style 💋",
            f"   {self.get_mood_face(mood)} Mood: {mood}/100",
            f"   🍽️ Hunger: {stats['hunger']}/100",
            f"   ⚡ Energy: {stats['energy']}/100",
            f"   💕 Fatigue: {stats['fatigue']}/100",
            f"",
            f"   💗 Intimacy: {intimacy}/1000",
            f"   ⭐ Level: LV{level} {title}",
            f"   📅 Met: {self.gf['meet_date']}",
            f"",
            f"   💬 \"{random.choice(RESPONSES[scene])}\"",
        ]
        
        return '\n'.join(lines)
    
    def interact(self, action: str) -> str:
        """Perform interaction"""
        if not self.gf:
            return "You don't have a girlfriend yet~ 💕"
        
        stats = self.gf["stats"]
        response_key = action
        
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
        
        response = random.choice(RESPONSES.get(response_key, RESPONSES["status"]))
        intimacy = stats["intimacy"]
        level, title = self.get_level(intimacy)
        
        lines = [
            f"\n💖 {NANAMI['name']}:",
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
        return random.choice(RESPONSES["status"]) + " 💕"
    
    def get_stats(self) -> str:
        """Get detailed stats"""
        if not self.gf:
            return "You don't have a girlfriend yet~ 💕"
        
        stats = self.gf["stats"]
        intimacy = stats["intimacy"]
        level, title = self.get_level(intimacy)
        
        lines = [
            f"\n📊 {NANAMI['name']}'s Profile",
            f"",
            f"   💗 Intimacy: {intimacy}/1000",
            f"   ⭐ Level: LV{level} {title}",
            f"   💬 Total Interactions: {self.gf.get('total_interactions', 0)}",
            f"   📅 Met: {self.gf['meet_date']}",
            f"",
            f"   {self.get_mood_face(stats['mood'])} Mood: {stats['mood']}/100",
            f"   🍽️ Hunger: {stats['hunger']}/100",
            f"   ⚡ Energy: {stats['energy']}/100",
            f"   💕 Fatigue: {stats['fatigue']}/100",
        ]
        
        return '\n'.join(lines)
    
    def get_expression_prompt(self, scene: str) -> str:
        """Get expression prompt for image generation"""
        return EXPRESSION_PROMPTS.get(scene, EXPRESSION_PROMPTS["status"])

# ============== Command Handler ==============

def handle_gf_command(command: str) -> str:
    """Handle gf commands"""
    gf = LunaGirlfriend()
    
    command = command.lower().strip().replace("/gf", "").strip()
    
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
        return gf.render_status("status") + "\n\n💡 Available: /gf status/feed/pet/play/sleep/hug/kiss/bath/stats"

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
