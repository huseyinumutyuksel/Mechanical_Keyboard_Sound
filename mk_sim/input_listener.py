"""
Input listener module. Handles global keyboard events.
"""
from pynput import keyboard

class InputListener:
    def __init__(self, on_press_callback, on_release_callback):
        self.listener = None
        self.running = False
        self.pressed_keys = set()
        self.on_press_callback = on_press_callback
        self.on_release_callback = on_release_callback

    def start(self):
        """Starts the keyboard listener."""
        if self.running:
            return
        
        self.listener = keyboard.Listener(on_press=self._on_press, on_release=self._on_release)
        self.listener.start()
        self.running = True

    def stop(self):
        """Stops the keyboard listener."""
        if not self.running:
            return
        
        if self.listener:
            self.listener.stop()
            self.listener.join()
            self.listener = None
        self.running = False
        self.pressed_keys.clear()

    def _on_press(self, key):
        try:
            key_str = str(key)
            if key_str not in self.pressed_keys:
                self.pressed_keys.add(key_str)
                if self.on_press_callback:
                    self.on_press_callback()
        except Exception as e:
            print(f"Error in on_press: {e}")

    def _on_release(self, key):
        try:
            key_str = str(key)
            if key_str in self.pressed_keys:
                self.pressed_keys.remove(key_str)
                if self.on_release_callback:
                    self.on_release_callback()
        except Exception as e:
            print(f"Error in on_release: {e}")
