"""
GUI module. Handles the user interface using Tkinter.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from .config import PROFILES

class AppGUI:
    def __init__(self, root, app_controller):
        self.root = root
        self.app = app_controller
        self.loc = self.app.localization
        
        self.root.title(self.loc.get("window_title"))
        self.root.geometry("450x600")
        self.root.resizable(False, False)
        
        # Styles
        self._setup_styles()
        
        # Main Container
        self.main_frame = ttk.Frame(self.root, padding="15")
        self.main_frame.pack(expand=True, fill="both")

        # Header
        self.header_label = ttk.Label(self.main_frame, text=self.loc.get("header_title"), style="Header.TLabel")
        self.header_label.pack(pady=(0, 15))

        # Language Selection
        self._create_language_panel(self.main_frame)

        # Controls
        self._create_control_panel(self.main_frame)
        self._create_profile_info_panel(self.main_frame)
        self._create_volume_panel(self.main_frame)
        self._create_category_panel(self.main_frame)

        # Profile Buttons
        self.profile_buttons_frame = ttk.Frame(self.main_frame, padding=10)
        self.profile_buttons_frame.pack(expand=True, fill="both")
        
        # Initial view
        self.refresh_ui()

    def _setup_styles(self):
        style = ttk.Style()
        style.configure("TFrame", background="#f0f0f0")
        style.configure("TLabel", background="#f0f0f0", font=("Helvetica", 10))
        style.configure("TButton", font=("Helvetica", 10, "bold"), padding=10)
        style.configure("Profile.TButton", font=("Helvetica", 9), padding=8)
        style.configure("Header.TLabel", font=("Helvetica", 14, "bold"))
        self.root.configure(bg="#f0f0f0")

    def _create_language_panel(self, parent):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=5)
        
        self.lang_label = ttk.Label(frame, text=self.loc.get("menu_language") + ":")
        self.lang_label.pack(side="left")
        
        lang_var = tk.StringVar(value=self.loc.language_code)
        
        def on_lang_change(val):
            self.app.set_language(val)
            self.refresh_ui()

        # Using buttons instead of option menu for immediate effect and cleaner look
        ttk.Button(frame, text="English", width=8, command=lambda: on_lang_change("en")).pack(side="right", padx=2)
        ttk.Button(frame, text="Türkçe", width=8, command=lambda: on_lang_change("tr")).pack(side="right", padx=2)

    def _create_control_panel(self, parent):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=10)
        
        self.status_label = ttk.Label(frame, text=self.loc.get("status_stopped"), foreground="red", font=("Helvetica", 11, "bold"))
        self.status_label.pack(side="left", expand=True)
        
        self.btn_start = ttk.Button(frame, text=self.loc.get("btn_start"), command=self.app.start_listening)
        self.btn_start.pack(side="left", padx=5)
        
        self.btn_stop = ttk.Button(frame, text=self.loc.get("btn_stop"), command=self.app.stop_listening)
        self.btn_stop.pack(side="left")

    def _create_profile_info_panel(self, parent):
        frame = ttk.Frame(parent, padding=10)
        frame.pack(fill="x", pady=10)
        
        self.profile_label = ttk.Label(frame, text="", font=("Helvetica", 10, "bold"))
        self.profile_label.pack()
        
        self.description_label = ttk.Label(frame, text="")
        self.description_label.pack()

    def _create_volume_panel(self, parent):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=10)
        
        self.volume_label = ttk.Label(frame, text="")
        self.volume_label.pack()
        
        self.volume_scale = ttk.Scale(frame, from_=0, to=1, orient="horizontal", command=self.app.set_volume)
        self.volume_scale.set(self.app.sound_manager.volume)
        self.volume_scale.pack(fill="x", expand=True, pady=(5,0))

    def _create_category_panel(self, parent):
        frame = ttk.Frame(parent)
        frame.pack(fill="x", pady=10)
        
        self.btn_cat_real = ttk.Button(frame, text="", command=lambda: self.show_category("realistic"))
        self.btn_cat_real.pack(side="left", expand=True, fill="x", padx=(0, 5))
        
        self.btn_cat_funny = ttk.Button(frame, text="", command=lambda: self.show_category("funny"))
        self.btn_cat_funny.pack(side="left", expand=True, fill="x", padx=(5, 0))

    def show_category(self, category):
        for widget in self.profile_buttons_frame.winfo_children():
            widget.destroy()
        
        filtered_profiles = [name for name, data in PROFILES.items() if data["category"] == category]
        
        for i, profile_name in enumerate(filtered_profiles):
            btn = ttk.Button(self.profile_buttons_frame, text=profile_name,
                           command=lambda p=profile_name: self.change_profile(p), style="Profile.TButton")
            btn.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="ew")
        
        self.profile_buttons_frame.columnconfigure((0, 1), weight=1)

    def change_profile(self, profile_name):
        self.app.change_profile(profile_name)
        self.refresh_profile_info()

    def refresh_profile_info(self):
        profile_name = self.app.sound_manager.current_profile
        profile_data = PROFILES[profile_name]
        
        self.profile_label.config(text=f"{self.loc.get('label_profile')} {profile_name}")
        
        desc_key = profile_data["description_key"]
        self.description_label.config(text=self.loc.get(desc_key))
        
        is_funny = profile_data["category"] == "funny"
        color = "#FF8C00" if is_funny else "black"
        self.profile_label.config(foreground=color)
        self.description_label.config(foreground=color)

    def refresh_ui(self):
        """Updates all text elements based on current language."""
        self.root.title(self.loc.get("window_title"))
        self.header_label.config(text=self.loc.get("header_title"))
        
        self.lang_label.config(text=self.loc.get("menu_language") + ":")
        
        if self.app.input_listener.running:
             self.status_label.config(text=self.loc.get("status_active"), foreground="green")
        else:
             self.status_label.config(text=self.loc.get("status_stopped"), foreground="red")
        
        self.btn_start.config(text=self.loc.get("btn_start"))
        self.btn_stop.config(text=self.loc.get("btn_stop"))
        
        vol_text = f"{self.loc.get('label_volume')} {int(self.app.sound_manager.volume * 100)}%"
        self.volume_label.config(text=vol_text)
        
        self.btn_cat_real.config(text=self.loc.get("cat_realistic"))
        self.btn_cat_funny.config(text=self.loc.get("cat_funny"))
        
        self.show_category("realistic") # Refresh buttons
        self.refresh_profile_info()

    def update_volume_label(self, val):
        vol_text = f"{self.loc.get('label_volume')} {int(float(val) * 100)}%"
        self.volume_label.config(text=vol_text)
