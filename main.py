import asyncio

import flet
import i18n

from app.router import route_change, view_pop
from managers import ClientStorageManager


async def main(page: flet.Page):
    await ClientStorageManager.initialize_defaults(page)

    safe_mode = await page.client_storage.get_async("safe_mode")
    if safe_mode:
        i18n.set("locale", "safe")
    else:
        i18n.set("locale", "norm")

    page.title = i18n.t("title")

    theme_mode = await page.client_storage.get_async("theme_mode")
    match theme_mode:
        case "system":
            page.theme_mode = flet.ThemeMode.SYSTEM
        case "dark":
            page.theme_mode = flet.ThemeMode.DARK
        case "light":
            page.theme_mode = flet.ThemeMode.LIGHT

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go("/")

if __name__ == "__main__":
    asyncio.run(flet.app_async(main, assets_dir="./assets"))