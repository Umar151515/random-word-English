import flet

from managers import ClientStorageManager


class SafeModeButton(flet.TextButton):
    def __init__(
        self,
        page: flet.Page
    ):
        super().__init__()
        self.page = page
        self.client_storage = ClientStorageManager()

        self.on_click = self.change_mode
        page.run_task(self.update_text)

    async def change_mode(self, event: flet.ControlEvent):
        safe_mode = await self.client_storage.get("safe_mode")
        new_mode = not safe_mode

        await self.client_storage.set("safe_mode", new_mode)

        self.page.title = (
            "Приложение для альтернативно одаренных" if new_mode else "Приложение для даунов"
        )
        self.page.update()

        await self.update_text()

    async def update_text(self):
        safe_mode = await self.client_storage.get("safe_mode")
        self.text = (
            "Выключить безопасный режим" if safe_mode else "Включить безопасный режим"
        )
        self.update()
