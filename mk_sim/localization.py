"""
Localization module for managing multi-language support.
"""

class Localization:
    def __init__(self, language_code="en"):
        self.language_code = language_code
        self.translations = {
            "en": {
                "window_title": "Mechanical Keyboard Simulator",
                "status_active": "Status: Active ✅",
                "status_stopped": "Status: Stopped ❌",
                "btn_start": "Start",
                "btn_stop": "Stop",
                "label_profile": "Profile:",
                "label_volume": "Volume:",
                "cat_realistic": "Realistic Sounds",
                "cat_funny": "Funny Sounds",
                "header_title": "🔧 Mechanical Keyboard Simulator",
                "error_title": "Error",
                "error_listener": "Keyboard listener could not be started:\n{}",
                "desc_mx_blue": "High clicky tactile switch",
                "desc_mx_brown": "Mid-level tactile switch",
                "desc_mx_red": "Linear and smooth",
                "desc_mx_black": "Heavy linear switch",
                "desc_mx_green": "Very high clicky tactile",
                "desc_model_m": "Legendary buckling spring",
                "desc_topre": "Electro-capacitive hybrid",
                "desc_gateron_pink": "Soft linear switch",
                "desc_frog": "Ribbit ribbit!",
                "desc_chicken": "Bock bock!",
                "desc_cow": "Moooo!",
                "desc_explosion": "Boom boom pow!",
                "desc_bell": "Ding dong!",
                "desc_note": "Musical keys",
                "desc_clap": "Bravo bravo!",
                "desc_car": "Beep beep!",
                "menu_language": "Language",
                "lang_en": "English",
                "lang_tr": "Türkçe"
            },
            "tr": {
                "window_title": "Mekanik Klavye Simülatörü",
                "status_active": "Durum: Aktif ✅",
                "status_stopped": "Durum: Durduruldu ❌",
                "btn_start": "Başlat",
                "btn_stop": "Durdur",
                "label_profile": "Profil:",
                "label_volume": "Ses Seviyesi:",
                "cat_realistic": "Gerçekçi Sesler",
                "cat_funny": "Komik Sesler",
                "header_title": "🔧 Mekanik Klavye Simülatörü",
                "error_title": "Hata",
                "error_listener": "Klavye dinleyici başlatılamadı:\n{}",
                "desc_mx_blue": "Yüksek tıkırtılı tactile switch",
                "desc_mx_brown": "Orta seviye tactile switch",
                "desc_mx_red": "Lineer ve pürüzsüz",
                "desc_mx_black": "Ağır lineer switch",
                "desc_mx_green": "Çok yüksek tıkırtılı tactile",
                "desc_model_m": "Efsanevi buckling spring",
                "desc_topre": "Elektro-kapasitif hibrit",
                "desc_gateron_pink": "Yumuşak lineer switch",
                "desc_frog": "Vırak vırak!",
                "desc_chicken": "Gıdak gıdak!",
                "desc_cow": "Möööö!",
                "desc_explosion": "Bum bum çuf!",
                "desc_bell": "Ding dong!",
                "desc_note": "Müzikal tuşlar",
                "desc_clap": "Bravo bravo!",
                "desc_car": "Bip bip!",
                "menu_language": "Dil",
                "lang_en": "English",
                "lang_tr": "Türkçe"
            }
        }

    def set_language(self, code):
        """Sets the current language."""
        if code in self.translations:
            self.language_code = code

    def get(self, key):
        """Returns the translated string for the given key."""
        return self.translations.get(self.language_code, {}).get(key, key)
