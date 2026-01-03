import i18n


i18n.load_path.append("./assets/locales")
i18n.set("file_format", "yml")
i18n.set("fallback", "safe")

class LocalesManager:
    def __init__(self, user_locale):
        self.locale = user_locale

    def __call__(self, key, **kwargs):
        return i18n.t(key, locale=self.locale, **kwargs)
    
    @property
    def file_format(self):
        return i18n.get("file_format")
    
    @file_format.setter
    def file_format(self, value):
        return i18n.set("file_format", value)
    
    @property
    def fallback(self):
        return i18n.get("fallback")
    
    @fallback.setter
    def fallback(self, value):
        return i18n.set("fallback", value)
    
    @property
    def load_path(self) -> list:
        return i18n.load_path