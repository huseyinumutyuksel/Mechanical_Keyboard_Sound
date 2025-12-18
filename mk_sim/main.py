"""
Main entry point for the Mechanical Keyboard Simulator.
"""
import tkinter as tk
import sys
from .localization import Localization
from .sound_generator import SoundGenerator
from .sound_manager import SoundManager
from .input_listener import InputListener
from .gui import AppGUI

class AppController:
    def __init__(self):
        self.localization = Localization("en")
        
        # Download Real Assets if needed
        from .asset_loader import download_assets
        print("Checking/Downloading assets...")
        download_assets()
        
        # Initialize Sound Logic
        print("Initializing Sound Generator...")
        self.generator = SoundGenerator()
        self.generator.generate_all()
        
        # Initialize Profile Manager
        from .profile_manager import ProfileManager
        self.profile_manager = ProfileManager()
        
        print("Initializing Sound Manager...")
        self.sound_manager = SoundManager()
        self.sound_manager.load_from_manager(self.profile_manager)
        
        # Initialize Input Listener
        self.input_listener = InputListener(
            on_press_callback=self.on_key_press,
            on_release_callback=self.on_key_release
        )
        
        # Initialize GUI
        print("Initializing GUI...")
        self.root = tk.Tk()
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.gui = AppGUI(self.root, self)

    def run(self):
        """Starts the application loop."""
        try:
            self.root.mainloop()
        except (KeyboardInterrupt, SystemExit):
            self.quit_app()

    def start_listening(self):
        try:
            self.input_listener.start()
            self.gui.refresh_ui()
            print("Listener started.")
        except Exception as e:
            msg = self.localization.get("error_listener").format(e)
            tk.messagebox.showerror(self.localization.get("error_title"), msg)

    def stop_listening(self):
        self.input_listener.stop()
        self.gui.refresh_ui()
        print("Listener stopped.")

    def on_key_press(self):
        self.sound_manager.play_key_press()

    def on_key_release(self):
        self.sound_manager.play_key_release()

    def change_profile(self, profile_name):
        self.sound_manager.set_profile(profile_name)

    def set_volume(self, value):
        self.sound_manager.set_volume(value)
        if hasattr(self, 'gui'):
            self.gui.update_volume_label(value)

    def set_language(self, code):
        self.localization.set_language(code)

    def quit_app(self):
        print("Quitting application...")
        self.stop_listening()
        self.sound_manager.quit()
        self.root.destroy()
        sys.exit()

def main():
    app = AppController()
    app.run()

if __name__ == "__main__":
    main()
