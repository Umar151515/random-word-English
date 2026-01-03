import flet

from ..views import (
    MainMenuView,
    InitialSetupView,
    CaptchaView
)
from managers import ClientStorageManager


async def route_change(event: flet.RouteChangeEvent):
    page: flet.Page = event.page
    route = page.route
    views = page.views
    client_storage = ClientStorageManager()

    
    if not await client_storage.get("initial_setup") and route != "/initial-setup":
        page.go("/initial-setup")
        return

    match route:
        case "/":
            views.clear()
            views.append(MainMenuView(page))
        case "/initial-setup":
            views.clear()
            views.append(InitialSetupView(page))
        case "/captcha-settings":
            views.append(CaptchaView(page, "settings"))

    page.update()