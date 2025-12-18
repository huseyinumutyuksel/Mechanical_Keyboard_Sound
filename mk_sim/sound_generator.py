"""
Sound generation module. Handles creating WAV files for keyboard sounds.
Attempts to use Scipy for better performance/quality, but falls back to standard 'wave' module if unavailable.
"""

import os
import random
import numpy as np
import wave
import struct
from .config import SOUND_CONFIGS

# Optional import
try:
    from scipy.io import wavfile
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False

class SoundGenerator:
    def __init__(self, sounds_dir="sounds"):
        self.sounds_dir = sounds_dir
        if not os.path.exists(self.sounds_dir):
            os.makedirs(self.sounds_dir)

    def generate_all(self):
        """Generates all defined sound files if they don't exist."""
        print(f"Checking sound files in {self.sounds_dir}...")
        sample_rate = 44100
        
        for filename, config in SOUND_CONFIGS.items():
            filepath = os.path.join(self.sounds_dir, filename)
            
            # Skip if file exists and has content
            if os.path.exists(filepath) and os.path.getsize(filepath) > 100:
                continue

            print(f"Generating {filename}...")
            duration = config["duration"]
            samples = int(sample_rate * duration)
            t = np.linspace(0, duration, samples, False)
            wave_data = np.zeros(samples)
            
            sound_type = config.get("type", "")

            if sound_type in ["mechanical", "buckling", "topre"]:
                wave_data = self._create_switch_sound(t, config["base_freq"], config["harmonics"], 
                                                config.get("click", False), sample_rate)
            
            elif sound_type == "animal":
                wave_data = self._create_animal_sound(t, samples, config)
            
            elif sound_type == "effect":
                wave_data = self._create_effect_sound(t, samples, config)

            elif sound_type == "bell":
                wave_data = self._create_bell_sound(t, config)
            
            elif sound_type == "musical":
                wave_data = self._create_musical_sound(t, config)
            
            # Apply common processing
            wave_data = self._apply_envelope(wave_data, config, duration, sample_rate)
            wave_data = self._normalize(wave_data)
            
            print(f"Generated {filename} | Max Amp: {np.max(np.abs(wave_data)):.4f}")
            self._save_to_wav(filepath, wave_data, sample_rate)

    def _create_switch_sound(self, t, base_freq, harmonics, has_click, sample_rate):
        """Generates a mechanical switch sound wave."""
        wave_data = np.zeros_like(t)
        for i, amp in enumerate(harmonics):
            wave_data += amp * np.sin(2 * np.pi * base_freq * (i + 1) * t)
        
        if has_click:
            click_samples = int(sample_rate * 0.01)
            if click_samples < len(wave_data):
                wave_data[:click_samples] += np.random.normal(0, 0.5, click_samples)
        
        # Body and spring resonance
        wave_data += 0.1 * np.sin(2 * np.pi * (base_freq / 4) * t) * np.exp(-2 * t)
        wave_data += 0.05 * np.sin(2 * np.pi * (base_freq / 2) * t) * np.exp(-5 * t)
        return wave_data

    def _create_animal_sound(self, t, samples, config):
        animal = config.get("animal_type", "frog")
        base_freq = config["base_freq"]
        duration = config["duration"]
        
        if animal == "frog":
            freq_mod = base_freq * (1 + 0.3 * np.sin(20 * np.pi * t))
            return np.sin(2 * np.pi * freq_mod * t) * np.exp(-5 * t)
        elif animal == "chicken":
            w = np.sin(2 * np.pi * base_freq * t) * (np.exp(-t * 20) - np.exp(-t*30))
            w += np.random.normal(0, 0.1, samples) * np.exp(-t * 20)
            return w
        elif animal == "cow":
            freq_mod = base_freq * (1 - 0.5 * t/duration)
            w = np.sin(2*np.pi * freq_mod * t)
            w += np.sin(2*np.pi * freq_mod*2 * t) * 0.5
            return w
        return np.zeros_like(t)

    def _create_effect_sound(self, t, samples, config):
        effect = config.get("effect_type", "")
        base_freq = config["base_freq"]
        
        if effect == "explosion":
            noise = np.random.normal(0, 1, samples)
            decay_rate = np.exp(-t * 8)
            freq_sweep = np.linspace(base_freq * 10, base_freq, samples)
            # Simple moving average filter
            avg_window = 10
            filtered_noise = np.convolve(noise, np.ones(avg_window)/avg_window, mode='same')
            return filtered_noise * decay_rate * np.sin(2 * np.pi * freq_sweep * t)
        elif effect == "clap":
            noise = np.random.normal(0, 1, int(samples/2))
            w = np.zeros(samples)
            w[:len(noise)] = noise
            w *= np.exp(-t * 30)
            return w
        elif effect == "horn":
            return np.sin(2 * np.pi * base_freq * t) + np.sin(2 * np.pi * base_freq * 1.25 * t) * 0.8
        elif effect == "echo":
            return np.sin(2 * np.pi * base_freq * t) * np.exp(-t * 10)
        return np.zeros_like(t)

    def _create_bell_sound(self, t, config):
        wave_data = np.zeros_like(t)
        for amp, i in zip(config["harmonics"], range(len(config["harmonics"]))):
            wave_data += amp * np.sin(2 * np.pi * config["base_freq"] * (i+1) * t)
        wave_data *= np.exp(-t * 3)
        return wave_data

    def _create_musical_sound(self, t, config):
        # Random note from scale
        note_freq = config["base_freq"] * (2**(random.choice([0, 2, 4, 5, 7, 9, 12])/12))
        wave_data = np.sin(2 * np.pi * note_freq * t)
        wave_data += np.sin(2 * np.pi * note_freq * 2 * t) * 0.5
        return wave_data

    def _apply_envelope(self, wave_data, config, duration, sample_rate):
        attack_time = config.get("attack", 0.01)
        decay_time = config.get("decay", duration * 0.7)
        attack_samples = int(sample_rate * min(attack_time, duration))
        decay_start_sample = int(sample_rate * (duration - min(decay_time, duration)))
        samples = len(wave_data)

        envelope = np.ones(samples)
        if attack_samples > 0:
            envelope[:attack_samples] = np.linspace(0, 1, attack_samples)
        if decay_start_sample < samples:
            envelope[decay_start_sample:] = np.linspace(1, 0, samples - decay_start_sample)
        
        return wave_data * envelope

    def _normalize(self, wave_data):
        max_val = np.max(np.abs(wave_data))
        if max_val > 0.001:
            return wave_data / max_val
        return wave_data

    def _save_to_wav(self, filepath, wave_data, sample_rate):
        # Convert to 16-bit
        wave_16bit = np.clip(wave_data * 32767, -32767, 32767).astype(np.int16)
        
        if SCIPY_AVAILABLE:
            try:
                stereo_wave = np.column_stack([wave_16bit, wave_16bit])
                wavfile.write(filepath, sample_rate, stereo_wave)
                return
            except Exception as e:
                print(f"Scipy write failed: {e}, using fallback.")
        
        # Fallback using standard 'wave' module
        try:
            with wave.open(filepath, 'w') as wav_file:
                wav_file.setnchannels(2) # Stereo
                wav_file.setsampwidth(2) # 2 bytes (16 bit)
                wav_file.setframerate(sample_rate)
                
                # Interleave for stereo: L, R, L, R...
                stereo_data = np.zeros(len(wave_16bit) * 2, dtype=np.int16)
                stereo_data[0::2] = wave_16bit
                stereo_data[1::2] = wave_16bit
                
                # Write data
                wav_file.writeframes(stereo_data.tobytes())
        except Exception as e:
            print(f"Error saving {filepath}: {e}")
