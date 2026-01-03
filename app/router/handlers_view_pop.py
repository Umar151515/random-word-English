import flet


async def view_pop(event: flet.ViewPopEvent):
    page: flet.Page = event.page
    views = page.views

    if len(views) > 1:
        views.pop()
        page.route = views[-1].route
        page.update()