
from mk_sim.sound_generator import SoundGenerator
from mk_sim.config import SOUND_CONFIGS
import numpy as np

def test():
    gen = SoundGenerator(sounds_dir="test_sounds")
    
    # Test Topre
    config = SOUND_CONFIGS["topre_press.wav"]
    duration = config["duration"]
    sample_rate = 44100
    samples = int(sample_rate * duration)
    t = np.linspace(0, duration, samples, False)
    
    print("Testing Topre Generation...")
    wave = gen._create_switch_sound(t, config["base_freq"], config["harmonics"], config.get("click", False), sample_rate)
    print(f"Topre Max val (raw): {np.max(np.abs(wave))}")
    
    # Test Frog
    config = SOUND_CONFIGS["frog_press.wav"]
    duration = config["duration"]
    samples = int(sample_rate * duration)
    t = np.linspace(0, duration, samples, False)

    print("Testing Frog Generation...")
    wave = gen._create_animal_sound(t, samples, config)
    print(f"Frog Max val (raw): {np.max(np.abs(wave))}")

if __name__ == "__main__":
    test()
