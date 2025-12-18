
import wave
import struct
import os
import numpy as np

def analyze(filename):
    path = os.path.join("sounds", filename)
    if not os.path.exists(path):
        print(f"{filename} MISSING")
        return

    try:
        with wave.open(path, 'r') as wf:
            print(f"--- {filename} ---")
            print(f"Channels: {wf.getnchannels()}")
            print(f"Width: {wf.getsampwidth()}")
            print(f"Rate: {wf.getframerate()}")
            frames = wf.getnframes()
            print(f"Frames: {frames}")
            
            data = wf.readframes(frames)
            # data is bytes. Convert to int16
            # Stereo: L R L R
            # Total bytes = frames * channels * width = frames * 2 * 2
            
            samples = np.frombuffer(data, dtype=np.int16)
            print(f"Sample count: {len(samples)}")
            print(f"Max Value: {np.max(np.abs(samples))}")
            if np.max(np.abs(samples)) < 100:
                print("!! SILENT !!")
            else:
                print("Has Audio.")
    except Exception as e:
        print(f"Error reading {filename}: {e}")

if __name__ == "__main__":
    analyze("topre_press.wav")
    analyze("frog_press.wav")
    analyze("blue_press.wav")
