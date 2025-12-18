
from mk_sim.sound_manager import SoundManager
from mk_sim.config import PROFILES
import time

def test_playback():
    print("Init Manager...")
    try:
        mgr = SoundManager()
        mgr.load_sounds()
    except Exception as e:
        print(f"Init failed: {e}")
        return

    print("Testing Topre...")
    mgr.set_profile("⌨️ Topre")
    mgr.play_key_press()
    time.sleep(0.5)

    print("Testing Frog...")
    mgr.set_profile("🐸 Frog")
    mgr.play_key_press()
    time.sleep(0.5)
    
    print("Testing Blue...")
    mgr.set_profile("🔵 Cherry MX Blue")
    mgr.play_key_press()
    time.sleep(0.5)

    print("Done.")

if __name__ == "__main__":
    test_playback()
