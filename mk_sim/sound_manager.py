"""
Sound Manager module. Handles loading and playing sounds.
"""

import os
import random
import pygame
from .config import PROFILES

class SoundManager:
    def __init__(self, sounds_dir="sounds"):
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        self.sounds = {}
        self.sounds_dir = sounds_dir
        self.current_profile = "🔵 Cherry MX Blue"
        self.volume = 0.7

    def load_sounds(self):
        """Loads sound files for all profiles."""
        self.sounds.clear()
        
        # Use profiles from ProfileManager if available, else PROFILES
        # But we expect profile_manager to be injected or used.
        # Ideally, we should inject it in __init__, but for now let's assume it's passed or we access it via AppController
        # For cleaner refactor, let's allow passing profiles map
        pass 
        
    def load_from_manager(self, profile_manager):
        self.sounds.clear()
        all_profiles = profile_manager.get_all_profiles()
        for profile, files in all_profiles.items():
            self.sounds[profile] = {}
            for key, filename in files.items():
                if key in ["keypress", "keyrelease"]:
                    filepath = os.path.join(self.sounds_dir, filename)
                    if os.path.exists(filepath):
                        try:
                            self.sounds[profile][key] = pygame.mixer.Sound(filepath)
                        except pygame.error as e:
                            print(f"Failed to load sound: {filepath} - {e}")

    def play_key_press(self):
        self._play("keypress")

    def play_key_release(self):
        self._play("keyrelease")

    def _play(self, event_type):
        profile_sounds = self.sounds.get(self.current_profile, {})
        sound = profile_sounds.get(event_type)
        if sound:
            # Slight pitch variation for realism could be done here if Pygame supported it easily,
            # but volume variation works well enough.
            sound.set_volume(self.volume * random.uniform(0.9, 1.0))
            sound.play()

    def set_profile(self, profile_name):
        if profile_name in PROFILES:
            self.current_profile = profile_name

    def set_volume(self, volume):
        self.volume = float(volume)

    def quit(self):
        pygame.mixer.quit()
