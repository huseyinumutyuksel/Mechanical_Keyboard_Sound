"""
Prompt Engine module.
Parses natural language prompts into SoundGenerator configurations.
"""
import random

class PromptEngine:
    def __init__(self):
        pass

    def parse(self, prompt):
        """
        Parses a text prompt and returns a configuration dictionary compatible with SoundGenerator.
        """
        prompt = prompt.lower()
        config = {
            "type": "mechanical",
            "base_freq": 1000,
            "duration": 0.3,
            "harmonics": [1.0, 0.5],
            "attack": 0.01,
            "decay": 0.1
        }

        # 1. Determine Type
        if any(w in prompt for w in ["frog", "toad", "croak"]):
            config["type"] = "animal"
            config["animal_type"] = "frog"
            config["base_freq"] = 400
        elif any(w in prompt for w in ["chicken", "cluck", "hen"]):
            config["type"] = "animal"
            config["animal_type"] = "chicken"
            config["base_freq"] = 800
        elif any(w in prompt for w in ["cow", "moo", "bull"]):
            config["type"] = "animal"
            config["animal_type"] = "cow"
            config["base_freq"] = 150
            config["duration"] = 0.6
        elif any(w in prompt for w in ["explode", "explosion", "boom", "bang"]):
            config["type"] = "effect"
            config["effect_type"] = "explosion"
            config["base_freq"] = 50
            config["duration"] = 0.8
        elif any(w in prompt for w in ["clap", "snap", "hand"]):
            config["type"] = "effect"
            config["effect_type"] = "clap"
            config["base_freq"] = 2000
            config["duration"] = 0.2
        elif any(w in prompt for w in ["horn", "car", "honk", "beep"]):
            config["type"] = "effect"
            config["effect_type"] = "horn"
            config["base_freq"] = 400
            config["duration"] = 0.4
        elif any(w in prompt for w in ["bell", "chime", "ding", "metal"]):
            config["type"] = "bell"
            config["base_freq"] = 1000
            config["duration"] = 1.0
        elif any(w in prompt for w in ["laser", "sci-fi", "alien"]):
            # Lasers are just sliding sines usually
            config["type"] = "animal" # Reuse simulated structure or make custom? 
            # Re-using 'cow' structure actually works well for lasers if freq is high and drops!
            config["animal_type"] = "cow" # Taking advantage of the pitch drop logic in cow
            config["base_freq"] = 2000
            config["duration"] = 0.3
        
        # 2. Modifiers
        if "high" in prompt or "sharp" in prompt or "tiny" in prompt:
            config["base_freq"] *= 1.5
        if "low" in prompt or "deep" in prompt or "heavy" in prompt:
            config["base_freq"] *= 0.6
        if "long" in prompt:
            config["duration"] *= 1.5
        if "short" in prompt or "quick" in prompt:
            config["duration"] *= 0.6
            
        return config
