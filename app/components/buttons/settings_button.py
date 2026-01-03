import flet


class SettingsButton(flet.IconButton):
    def __init__(self, page: flet.Page):
        super().__init__()
        self.page = page
        self.icon = flet.Icons.SETTINGS
        self.on_click = lambda e: self.page.go("/captcha-settings")