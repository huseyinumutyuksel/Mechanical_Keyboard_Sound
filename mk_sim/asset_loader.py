"""
Asset Loader module.
Downloads real sound samples and processes them (creating release sounds from press sounds).
"""
import os
import urllib.request
import wave
import struct
import random

SOURCES = {
    # High Quality GitHub Sources (all from karolpiczak/ESC-50)
    # Cow: Class 24
    "cow_press.wav": "https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/1-19118-A-24.wav",
    # Frog: Class 4
    "frog_press.wav": "https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/1-17970-A-4.wav",
    # Chicken (Rooster): Class 1
    "chicken_press.wav": "https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/1-26806-A-1.wav",
    # Car Horn: Class 43
    "car_press.wav": "https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/1-24076-A-43.wav"
}

def download_assets(target_dir="sounds"):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        
    for filename, url in SOURCES.items():
        filepath = os.path.join(target_dir, filename)
        # Always download to ensure update
        print(f"Downloading {filename} from {url}...")
        try:
            # Add headers to mime a browser
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                data = response.read()
                with open(filepath, 'wb') as f:
                    f.write(data)
            print("Download success.")

            # Auto-generate release
            release_name = filename.replace("press", "release")
            
            # Improve quality (Upsample/Normalize)
            improve_audio_quality(filepath)
            
            create_release_sound(filepath, os.path.join(target_dir, release_name))
            
        except Exception as e:
            print(f"Failed to download {filename}: {e}")

def improve_audio_quality(filepath):
    """
    Converts audio to 44.1kHz 16-bit to sound less 'old-school'.
    """
    try:
        import wave
        import audioop
        import numpy as np
        
        with wave.open(filepath, 'rb') as wav_in:
            params = wav_in.getparams()
            frames = wav_in.readframes(params.nframes)
            
        # Target: 44100Hz, 16-bit, Stereo/Mono preserved
        target_rate = 44100
        current_rate = params.framerate
        width = params.sampwidth
        channels = params.nchannels
        
        # 1. Convert to 16-bit if needed (1 byte -> 2 bytes)
        if width == 1:
            # Simple conversion for 8-bit unsigned -> 16-bit signed
            data = np.frombuffer(frames, dtype=np.uint8)
            # (x - 128) * 256
            data = (data.astype(np.int16) - 128) * 256
            frames = data.tobytes()
            width = 2
        elif width != 2:
            pass # Keep as is (likely 24 bit or float, skip specific processing)
            
        # 2. Resample if needed
        if current_rate != target_rate:
            frames, _ = audioop.ratecv(frames, width, channels, current_rate, target_rate, None)
            
        # Write back
        with wave.open(filepath, 'wb') as wav_out:
            wav_out.setnchannels(channels)
            wav_out.setsampwidth(2) # 16-bit
            wav_out.setframerate(target_rate)
            wav_out.writeframes(frames)
            print(f"Improved quality for {filepath}")
            
    except Exception as e:
        print(f"Quality improvement failed for {filepath}: {e}")

def create_release_sound(input_path, output_path):
    """
    Creates a 'release' sound by taking the 'press' sound, 
    shortening it, and fading it out.
    """
    try:
        with wave.open(input_path, 'rb') as wav_in:
            params = wav_in.getparams()
            frames = wav_in.readframes(params.nframes)
            
            import numpy as np
            
            width = params.sampwidth
            channels = params.nchannels
            
            # Convert to numpy
            dtype = np.int16 # assume 16 bit for now
            if width == 1: dtype = np.int8
            
            audio_data = np.frombuffer(frames, dtype=dtype)
            
            if channels == 2:
                audio_data = audio_data.reshape(-1, 2)
                
            # Process: Take first 60% or max 0.2s
            duration = len(audio_data) / params.framerate
            new_dur = min(duration * 0.6, 0.2)
            new_samples = int(new_dur * params.framerate)
            
            if new_samples < len(audio_data):
                audio_data = audio_data[:new_samples]
                
            # Fade Out
            fade_len = int(new_samples * 0.5)
            fade_curve = np.linspace(1.0, 0.0, fade_len)
            
            if channels == 2:
                # Apply to both channels
                audio_data[-fade_len:, 0] = audio_data[-fade_len:, 0] * fade_curve
                audio_data[-fade_len:, 1] = audio_data[-fade_len:, 1] * fade_curve
            else:
                 audio_data[-fade_len:] = audio_data[-fade_len:] * fade_curve
            
            # Reduce volume
            audio_data = (audio_data * 0.6).astype(dtype)
            
            # Write key release
            with wave.open(output_path, 'wb') as wav_out:
                wav_out.setparams(params)
                wav_out.setnframes(len(audio_data))
                wav_out.writeframes(audio_data.tobytes())
                print(f"Created release sound: {output_path}")

    except Exception as e:
        print(f"Error creating release sound: {e}")

if __name__ == "__main__":
    download_assets()
