"""
Configuration constants and profile definitions for the Mechanical Keyboard Simulator.
"""

# Sound profiles configuration
PROFILES = {
    "🔵 Cherry MX Blue": {
        "keypress": "blue_press.wav",
        "keyrelease": "blue_release.wav",
        "description_key": "desc_mx_blue",
        "category": "realistic"
    },
    "🟤 Cherry MX Brown": {
        "keypress": "brown_press.wav",
        "keyrelease": "brown_release.wav",
        "description_key": "desc_mx_brown",
        "category": "realistic"
    },
    "🔴 Cherry MX Red": {
        "keypress": "red_press.wav",
        "keyrelease": "red_release.wav",
        "description_key": "desc_mx_red",
        "category": "realistic"
    },
    "⚫ Cherry MX Black": {
        "keypress": "black_press.wav",
        "keyrelease": "black_release.wav",
        "description_key": "desc_mx_black",
        "category": "realistic"
    },
    "🟢 Cherry MX Green": {
        "keypress": "green_press.wav",
        "keyrelease": "green_release.wav",
        "description_key": "desc_mx_green",
        "category": "realistic"
    },
    "💻 IBM Model M": {
        "keypress": "buckling_press.wav",
        "keyrelease": "buckling_release.wav",
        "description_key": "desc_model_m",
        "category": "realistic"
    },
    "⌨️ Topre": {
        "keypress": "topre_press.wav",
        "keyrelease": "topre_release.wav",
        "description_key": "desc_topre",
        "category": "realistic"
    },
    "🌸 Gateron Pink": {
        "keypress": "gateron_press.wav",
        "keyrelease": "gateron_release.wav",
        "description_key": "desc_gateron_pink",
        "category": "realistic"
    },
    "🐸 Frog": {
        "keypress": "frog_press.wav",
        "keyrelease": "frog_release.wav",
        "description_key": "desc_frog",
        "category": "funny"
    },
    "🐔 Chicken": {
        "keypress": "chicken_press.wav",
        "keyrelease": "chicken_release.wav",
        "description_key": "desc_chicken",
        "category": "funny"
    },
    "🐄 Cow": {
        "keypress": "cow_press.wav",
        "keyrelease": "cow_release.wav",
        "description_key": "desc_cow",
        "category": "funny"
    },
    "💥 Explosion": {
        "keypress": "explosion_press.wav",
        "keyrelease": "explosion_release.wav",
        "description_key": "desc_explosion",
        "category": "funny"
    },
    "🔔 Bell": {
        "keypress": "bell_press.wav",
        "keyrelease": "bell_release.wav",
        "description_key": "desc_bell",
        "category": "funny"
    },
    "🎵 Note": {
        "keypress": "note_press.wav",
        "keyrelease": "note_release.wav",
        "description_key": "desc_note",
        "category": "funny"
    },
    "👏 Clap": {
        "keypress": "clap_press.wav",
        "keyrelease": "clap_release.wav",
        "description_key": "desc_clap",
        "category": "funny"
    },
    "🚗 Car": {
        "keypress": "car_press.wav",
        "keyrelease": "car_release.wav",
        "description_key": "desc_car",
        "category": "funny"
    }
}

# Detailed sound generation configurations
SOUND_CONFIGS = {
    "blue_press.wav": {"type": "mechanical", "base_freq": 2000, "duration": 0.15, "click": True, "harmonics": [1.0, 0.6, 0.3, 0.15], "attack": 0.01, "decay": 0.1},
    "blue_release.wav": {"type": "mechanical", "base_freq": 1500, "duration": 0.08, "click": False, "harmonics": [1.0, 0.4, 0.2], "attack": 0.005, "decay": 0.05},
    "brown_press.wav": {"type": "mechanical", "base_freq": 1800, "duration": 0.12, "click": True, "harmonics": [1.0, 0.5, 0.25], "attack": 0.015, "decay": 0.08},
    "brown_release.wav": {"type": "mechanical", "base_freq": 1300, "duration": 0.06, "click": False, "harmonics": [1.0, 0.3, 0.15], "attack": 0.01, "decay": 0.04},
    "red_press.wav": {"type": "mechanical", "base_freq": 1600, "duration": 0.10, "click": False, "harmonics": [1.0, 0.4, 0.2], "attack": 0.02, "decay": 0.06},
    "red_release.wav": {"type": "mechanical", "base_freq": 1200, "duration": 0.05, "click": False, "harmonics": [1.0, 0.3], "attack": 0.01, "decay": 0.03},
    "black_press.wav": {"type": "mechanical", "base_freq": 1400, "duration": 0.08, "click": False, "harmonics": [1.0, 0.3, 0.1], "attack": 0.025, "decay": 0.05},
    "black_release.wav": {"type": "mechanical", "base_freq": 1000, "duration": 0.04, "click": False, "harmonics": [1.0, 0.2], "attack": 0.01, "decay": 0.02},
    "green_press.wav": {"type": "mechanical", "base_freq": 2200, "duration": 0.18, "click": True, "harmonics": [1.0, 0.7, 0.4, 0.2], "attack": 0.005, "decay": 0.12},
    "green_release.wav": {"type": "mechanical", "base_freq": 1600, "duration": 0.09, "click": False, "harmonics": [1.0, 0.5, 0.25], "attack": 0.005, "decay": 0.06},
    "buckling_press.wav": {"type": "mechanical", "base_freq": 1800, "duration": 0.20, "click": True, "harmonics": [1.0, 0.8, 0.5, 0.3, 0.15], "attack": 0.02, "decay": 0.15},
    "buckling_release.wav": {"type": "mechanical", "base_freq": 1400, "duration": 0.12, "click": False, "harmonics": [1.0, 0.6, 0.3], "attack": 0.01, "decay": 0.08},
    "topre_press.wav": {"type": "mechanical", "base_freq": 1700, "duration": 0.14, "click": False, "harmonics": [1.0, 0.4, 0.15], "attack": 0.03, "decay": 0.08},
    "topre_release.wav": {"type": "mechanical", "base_freq": 1300, "duration": 0.07, "click": False, "harmonics": [1.0, 0.3], "attack": 0.02, "decay": 0.04},
    "gateron_press.wav": {"type": "mechanical", "base_freq": 1500, "duration": 0.09, "click": False, "harmonics": [1.0, 0.35, 0.15], "attack": 0.02, "decay": 0.05},
    "gateron_release.wav": {"type": "mechanical", "base_freq": 1100, "duration": 0.04, "click": False, "harmonics": [1.0, 0.25], "attack": 0.01, "decay": 0.02},
    "frog_press.wav": {"type": "animal", "base_freq": 400, "duration": 0.3, "animal_type": "frog"},
    "frog_release.wav": {"type": "animal", "base_freq": 350, "duration": 0.2, "animal_type": "frog"},
    "chicken_press.wav": {"type": "animal", "base_freq": 800, "duration": 0.4, "animal_type": "chicken"},
    "chicken_release.wav": {"type": "animal", "base_freq": 600, "duration": 0.2, "animal_type": "chicken"},
    "cow_press.wav": {"type": "animal", "base_freq": 200, "duration": 0.6, "animal_type": "cow"},
    "cow_release.wav": {"type": "animal", "base_freq": 150, "duration": 0.3, "animal_type": "cow"},
    "explosion_press.wav": {"type": "effect", "base_freq": 50, "duration": 0.8, "effect_type": "explosion"},
    "explosion_release.wav": {"type": "effect", "base_freq": 80, "duration": 0.3, "effect_type": "echo"},
    "bell_press.wav": {"type": "bell", "base_freq": 1000, "duration": 1.0, "harmonics": [1.0, 0.6, 0.36, 0.25, 0.16]},
    "bell_release.wav": {"type": "bell", "base_freq": 800, "duration": 0.5, "harmonics": [1.0, 0.5, 0.25]},
    "note_press.wav": {"type": "musical", "base_freq": 440, "duration": 0.3},
    "note_release.wav": {"type": "musical", "base_freq": 330, "duration": 0.2},
    "clap_press.wav": {"type": "effect", "base_freq": 2000, "duration": 0.2, "effect_type": "clap"},
    "clap_release.wav": {"type": "effect", "base_freq": 1500, "duration": 0.1, "effect_type": "echo"},
    "car_press.wav": {"type": "effect", "base_freq": 500, "duration": 0.4, "effect_type": "horn"},
    "car_release.wav": {"type": "effect", "base_freq": 400, "duration": 0.2, "effect_type": "echo"},
}
