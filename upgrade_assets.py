
import os
import wave
import audioop
import numpy as np
from mk_sim import asset_loader

SOUNDS_DIR = "sounds"

def force_upgrade():
    print(f"Upgrading assets in {SOUNDS_DIR}...")
    if not os.path.exists(SOUNDS_DIR):
        print("Sounds dir not found.")
        return

    for filename in os.listdir(SOUNDS_DIR):
        if filename.endswith(".wav"):
            filepath = os.path.join(SOUNDS_DIR, filename)
            try:
                # 1. Improve Quality
                asset_loader.improve_audio_quality(filepath)
                
                # 2. If it's a press sound, regenerate release to ensure it matches
                if "press" in filename:
                    release_name = filename.replace("press", "release")
                    release_path = os.path.join(SOUNDS_DIR, release_name)
                    # We always regenerate release to match the new high-quality press
                    asset_loader.create_release_sound(filepath, release_path)
                    
            except Exception as e:
                print(f"Error upgrading {filename}: {e}")
                
    print("Upgrade complete.")

if __name__ == "__main__":
    force_upgrade()
