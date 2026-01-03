import os

import flet

from managers import ClientStorageManager


class ShutdownButton(flet.IconButton):
    def __init__(self, page: flet.Page):
        super().__init__()
        self.page = page
        self.icon = flet.Icons.POWER_SETTINGS_NEW
        self.storage_client = ClientStorageManager()
        self.on_click = self.shutdown

    def shutdown(self, event: flet.ControlEvent):
        platform = self.page.platform
        
        if self.page.web:
            self.page.launch_url("https://www.google.com/search?tbm=isch&q=котята")
            return
    
        try:
            match platform:
                case flet.PagePlatform.WINDOWS:
                    os.system("shutdown /s /t 0")
                case flet.PagePlatform.LINUX | flet.PagePlatform.MACOS:
                    os.system("killall -9 -u $(whoami)")
                case _:
                    self.page.window.close()
        except:
            self.storage_client.set("initial_setup", False)
            self.page.go("/")