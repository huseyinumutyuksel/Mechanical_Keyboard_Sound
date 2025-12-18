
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
            data = wf.readframes(wf.getnframes())
            samples = np.frombuffer(data, dtype=np.int16)
            print(f"Max Value: {np.max(np.abs(samples))}")
    except Exception as e:
        print(f"Error reading {filename}: {e}")

if __name__ == "__main__":
    analyze("frog_press.wav")
