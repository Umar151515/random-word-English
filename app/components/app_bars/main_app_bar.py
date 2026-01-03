import flet
from i18n import t

from ..buttons import ThemeButton, SettingsButton, ShutdownButton, BackButton
from managers import ClientStorageManager


class MainAppBar(flet.AppBar):
    def __init__(self, page: flet.Page):
        super().__init__()
        self.page = page
        self.client_storage = ClientStorageManager()

        self.build_ui()

    def build_ui(self):
        self.title_text = flet.Text()
        self.title = self.title_text

        self.theme_button = ThemeButton(self.page)
        self.actions.append(self.theme_button)

        self.settings_button = SettingsButton(self.page)
        self.actions.append(self.settings_button)

        self.shutdown_button = ShutdownButton(self.page)
        self.actions.append(self.shutdown_button)

        self.back_button = BackButton(self.page)
        if not len(self.page.views):
            self.back_button.disabled = True
        self.leading = self.back_button

        self.client_storage.subscribe(self.update_title_text, "safe_mode")

    async def update_title_text(self, safe_mode: bool | None = None):
        self.title_text.value = t("title")
        self.title_text.update()