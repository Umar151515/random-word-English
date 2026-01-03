import inspect
from typing import Callable, Awaitable

import flet

from ..components.app_bars import MainAppBar
from managers import ClientStorageManager


class InitialSetupView(flet.View):
    def __init__(
            self,
            page: flet.Page,
            required_password: str = "Я гей"
        ):
        super().__init__()
        self.route = "initial-setup"
        self.page = page
        self.required_password = required_password
        self.client_storage = ClientStorageManager()
        
        self.build_ui()

    def build_ui(self):
        self.horizontal_alignment = flet.CrossAxisAlignment.CENTER
        self.vertical_alignment = flet.MainAxisAlignment.CENTER
        
        self.appbar = MainAppBar(self.page)
        self.appbar.settings_button.disabled = True
        
        self.text_notification = flet.Text(f"Для начала, пожалуйста, Долбаеб, введи «{self.required_password}». Это нужно сделать всего один раз, это сообщение больше не появится.")
        self.controls.append(self.text_notification)

        self.text_field = flet.TextField(
            hint_text=f"Если ты слишком тупой, то введи «{self.required_password}» сюда",
            expand=False,
            on_submit=self.check_text_field
        )
        self.controls.append(self.text_field)
        
        self.ok_button = flet.Button(
            text="Проверить",
            on_click=self.check_text_field
        )
        self.controls.append(self.ok_button)

    async def check_text_field(self, event: flet.ControlEvent):
        if self.text_field.value.lower() == self.required_password.lower():
            self.page.go("/")
            await self.client_storage.set("initial_setup", True)
        elif self.text_field.value:
            self.text_field.error_text = "НЕВЕРНО БЛЯТЬ."
            self.text_field.update()