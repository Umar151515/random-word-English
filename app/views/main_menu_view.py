import flet

from ..components.app_bars import MainAppBar
from managers import ClientStorageManager


class MainMenuView(flet.View):
    def __init__(self, page: flet.Page):
        super().__init__()
        self.route = "/"
        self.page = page
        self.client_storage = ClientStorageManager()

        self.build_ui()

    def build_ui(self):
        self.horizontal_alignment = flet.CrossAxisAlignment.CENTER
        self.vertical_alignment = flet.MainAxisAlignment.CENTER

        self.appbar = MainAppBar(self.page)