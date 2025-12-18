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
        self.root.geometry("500x700") # Increased size for better layout
        self.root.resizable(False, False)
        
        # Styles
        self._setup_styles()
        
        # Notebook for Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill="both")
        
        # Tab 1: Simulator
        self.tab_sim = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_sim, text="Simulator")
        self._init_sim_tab(self.tab_sim)
        
        # Tab 2: Sound Lab (New)
        self.tab_lab = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_lab, text="Sound Lab")
        self._init_lab_tab(self.tab_lab)

        # Initial view
        self.refresh_ui()

    def _init_sim_tab(self, parent):
        # Main Container
        self.main_frame = ttk.Frame(parent, padding="15")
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

    def _init_lab_tab(self, parent):
        from .prompt_engine import PromptEngine
        from tkinter import filedialog
        import os
        from .asset_loader import create_release_sound
        
        self.prompt_engine = PromptEngine()
        
        frame = ttk.Frame(parent, padding=20)
        frame.pack(fill="both", expand=True)
        
        ttk.Label(frame, text="Easy Sound Importer", style="Header.TLabel").pack(pady=(0, 20))
        
        # --- Section 1: Single File Import ---
        manual_frame = ttk.LabelFrame(frame, text="Quick Add", padding=10)
        manual_frame.pack(fill="x", pady=5)
        
        # Profile Name
        ttk.Label(manual_frame, text="Profile Name:").grid(row=0, column=0, sticky="w")
        self.entry_name = ttk.Entry(manual_frame)
        self.entry_name.grid(row=0, column=1, sticky="ew", padx=5)
        
        # Category
        ttk.Label(manual_frame, text="Category:").grid(row=1, column=0, sticky="w", pady=5)
        self.combo_category = ttk.Combobox(manual_frame, values=["custom", "realistic", "funny"])
        self.combo_category.set("custom")
        self.combo_category.grid(row=1, column=1, sticky="ew", padx=5)
        
        # Files
        self.file_path = tk.StringVar()
        
        def browse_file():
            path = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
            if path: self.file_path.set(path)
            
        ttk.Button(manual_frame, text="Select Sound File...", command=browse_file).grid(row=2, column=0, pady=10)
        ttk.Label(manual_frame, textvariable=self.file_path, wraplength=300).grid(row=2, column=1, sticky="w")
        
        # Option: Auto-Release
        self.var_auto_release = tk.BooleanVar(value=True)
        ttk.Checkbutton(manual_frame, text="Auto-create release sound (Recommended)", variable=self.var_auto_release).grid(row=3, column=0, columnspan=2, sticky="w")
        
        ttk.Button(manual_frame, text="Save to Library", command=self._save_custom_profile).grid(row=4, column=0, columnspan=2, pady=15, sticky="ew")

        manual_frame.columnconfigure(1, weight=1)

        # Usage Tip
        usage_frame = ttk.LabelFrame(frame, text="How to get sounds?", padding=10)
        usage_frame.pack(fill="x", pady=20)
        
        tips = ("1. Download standard WAV files from the internet.\n"
                "2. Select the file above.\n"
                "3. We automatically create the 'key release' sound for you!")
        ttk.Label(usage_frame, text=tips, justify="left").pack(anchor="w")

    def _save_custom_profile(self):
        name = self.entry_name.get().strip()
        cat = self.combo_category.get().strip()
        f_path = self.file_path.get()
        
        if not name or not f_path:
            messagebox.showerror("Error", "Please fill name and select a sound.")
            return

        try:
             # Imports
             from .asset_loader import create_release_sound
             
             # 1. Copy Press Sound
             new_press = self.app.profile_manager.add_custom_sound_file(f_path)
             press_full_path = os.path.join(self.app.profile_manager.sounds_dir, new_press)
             
             # 2. Create Release Sound
             if self.var_auto_release.get():
                base_name = os.path.splitext(new_press)[0]
                new_release = f"{base_name}_release.wav"
                release_full_path = os.path.join(self.app.profile_manager.sounds_dir, new_release)
                create_release_sound(press_full_path, release_full_path)
             else:
                new_release = new_press # Use same sound if user unchecked? Or maybe force it.
             
             data = {
                 "keypress": new_press,
                 "keyrelease": new_release,
                 "description_key": "desc_custom", 
                 "category": cat
             }
             
             self.app.profile_manager.save_user_profile(name, data)
             self._reload_resources()
             messagebox.showinfo("Success", f"Profile '{name}' saved!\nRelease sound auto-generated.")
             self.entry_name.delete(0, tk.END)
             self.file_path.set("")
             
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _preview_ai(self, mode):
        # Deprecated/Removed feature as per new plan (Using assets instead)
        pass

    def _save_ai_profile(self):
         # Deprecated
        pass
            
    def _reload_resources(self):
        # Reload sound manager
        self.app.sound_manager.load_from_manager(self.app.profile_manager)
        # Refresh UI categories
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
        
        # FIX: Use dynamic profiles from manager, not static config
        all_profiles = self.app.profile_manager.get_all_profiles()
        
        # Logic change: The config.PROFILES structure might differ slightly from simple dict if I didn't handle update correctly?
        # ProfileManager.get_all_profiles() returns a dictionary of {name: data} just like PROFILES.
        
        filtered_profiles = [name for name, data in all_profiles.items() if data.get("category", "custom") == category]
        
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
        all_profiles = self.app.profile_manager.get_all_profiles()
        
        if profile_name not in all_profiles:
             # Fallback if somehow current profile is deleted or invalid
             profile_name = "🔵 Cherry MX Blue"
             self.app.change_profile(profile_name)
             
        profile_data = all_profiles[profile_name]
        
        self.profile_label.config(text=f"{self.loc.get('label_profile')} {profile_name}")
        
        # Handle description key gracefully
        desc_key = profile_data.get("description_key", "")
        desc_text = self.loc.get(desc_key) if desc_key.startswith("desc_") else desc_key
        if not desc_text: desc_text = "Custom Profile"
        
        self.description_label.config(text=desc_text)
        
        is_funny = profile_data.get("category") == "funny"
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
