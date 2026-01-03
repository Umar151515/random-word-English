import flet


class BackButton(flet.IconButton):
    def __init__(self, page: flet.Page):
        super().__init__()
        self.page = page
        self.icon = flet.Icons.ARROW_BACK
        self.on_click = self.back_view

    def back_view(self, event: flet.ControlEvent):
        views = self.page.views

        if len(views) > 1:
            views.pop()
            self.page.route = views[-1].route
            self.page.update()