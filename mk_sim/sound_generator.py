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

    def generate_single_custom(self, config):
        """Generates a single sound array based on provided config. Returns the wave data (normalized)."""
        sample_rate = 44100
        duration = config.get("duration", 0.3)
        samples = int(sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        wave_data = np.zeros(samples)
        
        sound_type = config.get("type", "mechanical")

        if sound_type in ["mechanical", "buckling", "topre"]:
            # Fill in defaults if missing
            base_freq = config.get("base_freq", 500)
            harmonics = config.get("harmonics", [1.0, 0.5])
            click = config.get("click", False)
            wave_data = self._create_switch_sound(t, base_freq, harmonics, click, sample_rate)
        
        elif sound_type == "animal":
            wave_data = self._create_animal_sound(t, samples, config)
        
        elif sound_type == "effect":
            wave_data = self._create_effect_sound(t, samples, config)

        elif sound_type == "bell":
            wave_data = self._create_bell_sound(t, config)
        
        elif sound_type == "musical":
            wave_data = self._create_musical_sound(t, config)
        
        # Apply standard processing
        wave_data = self._apply_envelope(wave_data, config, duration, sample_rate)
        wave_data = self._normalize(wave_data)
        
        return wave_data, sample_rate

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
        
        if animal == "chicken":
            # Realism: "Cluck" -> Short tonal burst + breathy noise + pitch drop
            # 1. White Noise base
            noise = np.random.normal(0, 1, samples)
            
            # 2. Bandpass Filter (Simulating throat resonance)
            # Simple approximation: Modulated sine multiplication (AM) instead of true filter
            # Pitch envelope: High to low drop
            pitch_env = base_freq * (1.0 - 0.5 * (t / duration)**2)
            resonance = np.sin(2 * np.pi * pitch_env * t)
            
            # 3. Apply resonance to noise (subtractive-ish)
            # Mix pure tone + noise
            tone = np.sin(2 * np.pi * pitch_env * t)
            mixed = noise * 0.7 * resonance + tone * 0.3
            
            # 4. Amplitude Envelope: Sharp attack, short decay
            env = np.exp(-t * 15)
            env[0:int(samples*0.01)] *= np.linspace(0, 1, int(samples*0.01))
            
            return mixed * env

        elif animal == "cow":
            # "Moo" -> Sawtooth-ish wave through Low Pass Filter
            # 1. Sawtooth approximation
            saw = np.zeros_like(t)
            for i in range(1, 15):
                saw += (1/i) * np.sin(2 * np.pi * base_freq * i * t)
            
            # 2. Filter Sweep (Wah-wah effect)
            # LFO for filter cutoff
            lfo = 1 + 0.5 * np.sin(2 * np.pi * (1/duration) * t) 
            # Apply "filter" by dampening higher harmonics over time (pseudo-filter)
            # Actually just FM is better for vocal vowel sounds "Oooo"
            # Carrier = Base, Modulator = Formant
            
            formant_freq = base_freq * 2.5
            mod = np.sin(2 * np.pi * formant_freq * t) * lfo
            
            # Vibrato
            vibrato = 1 + 0.05 * np.sin(2 * np.pi * 5 * t)
            
            w = np.sin(2 * np.pi * base_freq * vibrato * t + mod)
            
            # Soft envelope
            env = np.ones_like(t)
            attack = int(samples * 0.2)
            env[:attack] = np.linspace(0, 1, attack)
            env[attack:] = np.linspace(1, 0.4, samples-attack)
            
            return w * env

        elif animal == "frog":
            # "Croak" -> Pulse train + Noise + Filter
            # Pulse train: Low freq impulses
            pulse_freq = 25 # Hz (rattle speed)
            pulse = np.sin(2 * np.pi * pulse_freq * t)
            pulse = np.where(pulse > 0.8, 1.0, 0.0)
            
            # Carrier tone (Throat size)
            throat = np.sin(2 * np.pi * base_freq * t)
            
            # Noise texture
            noise = np.random.normal(0, 0.5, samples)
            
            # Combine: The pulse leads the amplitude of the throat tone + noise
            w = (throat + noise) * pulse
            
            # Envelope: Swell
            env = np.sin(np.pi * t / duration)
            return w * env
            
        return np.zeros_like(t)

    def _create_effect_sound(self, t, samples, config):
        effect = config.get("effect_type", "")
        base_freq = config["base_freq"]
        
        if effect == "explosion":
            # Pink/Brown noise approximation for rumble
            white = np.random.normal(0, 1, samples)
            # Low pass filter (moving average)
            window_size = 50
            brown = np.convolve(white, np.ones(window_size)/window_size, mode='same')
            
            # Boom envelope
            env = np.exp(-t * 5)
            # Crackle (high freq noise bursts)
            crackle = np.random.normal(0, 0.5, samples) * np.exp(-t * 20)
            
            return brown * env * 2.0 + crackle
            
        elif effect == "clap":
            # Burst of filtered noise
            noise = np.random.normal(0, 1, samples)
            # Bandpass filter approximation (Sine windowing)
            bp = np.sin(2 * np.pi * 1000 * t) 
            
            # Sharp envelope
            env = np.exp(-t * 40)
            # Multiple reflections (claps are rarely single impulse)
            w = noise * env
            # Add early reflection
            delay_samples = int(0.01 * 44100)
            if delay_samples < samples:
                w[delay_samples:] += w[:-delay_samples] * 0.5
                
            return w

        elif effect == "horn":
            # Car Horn: Needs to be harsh and loud.
            # Dual tone saw/square mix
            # Tone A: ~400Hz, Tone B: ~500Hz (Discords slightly)
            f1 = base_freq
            f2 = base_freq * 1.2
            
            # Approximate Square wave (Odd harmonics)
            sq1 = np.sin(2 * np.pi * f1 * t) + 0.3 * np.sin(2 * np.pi * f1 * 3 * t) + 0.2 * np.sin(2 * np.pi * f1 * 5 * t)
            sq2 = np.sin(2 * np.pi * f2 * t) + 0.3 * np.sin(2 * np.pi * f2 * 3 * t) + 0.2 * np.sin(2 * np.pi * f2 * 5 * t)
            
            mix = (sq1 + sq2) * 0.5
            
            # Distortion (Hard Clipping)
            # Amplify then clip
            mix = mix * 3.0
            mix = np.clip(mix, -0.9, 0.9)
            
            return mix

        elif effect == "echo":
             # Simple beep with delay
            sig = np.sin(2 * np.pi * base_freq * t) * np.exp(-t * 10)
            # Echo
            delay_samples = int(0.15 * 44100)
            out = np.copy(sig)
            if delay_samples < samples:
                 out[delay_samples:] += sig[:-delay_samples] * 0.4
            return out
            
        return np.zeros_like(t)

    def _create_bell_sound(self, t, config):
        # Inharmonic spectrum for metallic sound
        freqs = [1.0, 2.0, 3.0, 4.2, 5.4] # Non-integer harmonics
        amps =  [1.0, 0.6, 0.4, 0.2, 0.1]
        decays = [1.0, 1.5, 2.0, 4.0, 5.0]
        
        w = np.zeros_like(t)
        base = config["base_freq"]
        
        for f_mul, amp, dec in zip(freqs, amps, decays):
            w += amp * np.sin(2 * np.pi * base * f_mul * t) * np.exp(-t * dec)
            
        return w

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
