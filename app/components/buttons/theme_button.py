import flet

from managers import ClientStorageManager


class ThemeButton(flet.IconButton):
    def __init__(self, page: flet.Page):
        super().__init__()
        self.page = page
        self.client_storage = ClientStorageManager()

        self._update_icon()

        self.on_click = self.change_theme

    async def change_theme(self, event: flet.ControlEvent):
        match self.page.theme_mode:
            case flet.ThemeMode.SYSTEM:
                self.page.theme_mode = flet.ThemeMode.DARK
                await self.client_storage.set("theme_mode", "dark")
            case flet.ThemeMode.DARK:
                self.page.theme_mode = flet.ThemeMode.LIGHT
                await self.client_storage.set("theme_mode", "light")
            case flet.ThemeMode.LIGHT:
                self.page.theme_mode = flet.ThemeMode.SYSTEM
                await self.client_storage.set("theme_mode", "system")
        self._update_icon()
        self.page.update()

    def _update_icon(self):
        match self.page.theme_mode:
            case flet.ThemeMode.SYSTEM:
                self.icon = flet.Icons.COMPUTER
            case flet.ThemeMode.DARK:
                self.icon = flet.Icons.DARK_MODE
            case  flet.ThemeMode.LIGHT:
                self.icon = flet.Icons.LIGHT_MODE
        self.update()