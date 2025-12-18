"""
Profile Manager module.
Handles loading and saving of sound profiles (both built-in and user-custom).
"""
import json
import os
import shutil
from .config import PROFILES

class ProfileManager:
    def __init__(self, user_file="user_profiles.json", sounds_dir="sounds"):
        self.user_file = user_file
        self.sounds_dir = sounds_dir
        self.profiles = PROFILES.copy()
        
        # Load user profiles
        self.load_user_profiles()

    def load_user_profiles(self):
        """Loads user profiles from JSON."""
        if os.path.exists(self.user_file):
            try:
                with open(self.user_file, 'r', encoding='utf-8') as f:
                    user_data = json.load(f)
                    self.profiles.update(user_data)
            except Exception as e:
                print(f"Error loading user profiles: {e}")

    def save_user_profile(self, name, data):
        """Saves a new user profile."""
        # Update in-memory
        self.profiles[name] = data
        
        # Determine what to save to disk (filter out defaults)
        to_save = {}
        if os.path.exists(self.user_file):
             try:
                with open(self.user_file, 'r', encoding='utf-8') as f:
                    to_save = json.load(f)
             except:
                 pass
        
        to_save[name] = data
        
        try:
            with open(self.user_file, 'w', encoding='utf-8') as f:
                json.dump(to_save, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Error saving user profiles: {e}")

    def add_custom_sound_file(self, source_path):
        """Copies a custom sound file to the sounds directory and returns the new filename."""
        if not os.path.exists(self.sounds_dir):
            os.makedirs(self.sounds_dir)
            
        filename = os.path.basename(source_path)
        dest_path = os.path.join(self.sounds_dir, filename)
        
        # If file exists, maybe rename? For now, overwrite or simple integers
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(dest_path):
            filename = f"{base}_{counter}{ext}"
            dest_path = os.path.join(self.sounds_dir, filename)
            counter += 1
            
        shutil.copy2(source_path, dest_path)
        return filename

    def get_all_profiles(self):
        return self.profiles

    def get_categories(self):
        categories = set(p.get("category", "custom") for p in self.profiles.values())
        return list(categories)
