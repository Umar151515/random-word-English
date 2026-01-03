import asyncio
import random
import time

import flet

from ..components.app_bars import MainAppBar
from managers import ClientStorageManager


class CaptchaView(flet.View):
    def __init__(self, page: flet.Page, success_route: str):
        super().__init__()
        self.route = f"/captcha-{success_route}"
        self.page = page
        self.success_route = success_route
        self.client_storage = ClientStorageManager()

        self.games_to_pass = 3
        self.games_passed_count = 0
        
        self.available_games = [
            self.game_slider_hell,
            self.game_runaway_button,
            self.game_color_confusion,
            self.game_impossible_switches
        ]

        page.run_task(self.build_ui)

    async def build_ui(self):
        self.horizontal_alignment = flet.CrossAxisAlignment.CENTER
        self.vertical_alignment = flet.MainAxisAlignment.CENTER

        self.appbar = MainAppBar(self.page)
        self.appbar.settings_button.disabled = True

        self.main_container = flet.Container(
            width=400,
            padding=7,
            border=flet.border.all(1, flet.Colors.OUTLINE),
            content=await self.get_start_screen(),
            bgcolor=flet.Colors.SURFACE_CONTAINER_HIGHEST,
            border_radius=5,
            animate_size=flet.Animation(600, flet.AnimationCurve.ELASTIC_OUT)
        )
        self.controls.append(self.main_container)

        self.update()

    async def get_start_screen(self) -> flet.Column:
        main_captcha_column = flet.Column(
            horizontal_alignment=flet.CrossAxisAlignment.STRETCH,
            spacing=1
        )

        captcha_row = flet.Row(
            alignment=flet.MainAxisAlignment.SPACE_BETWEEN, 
            vertical_alignment=flet.CrossAxisAlignment.CENTER
        )
        main_captcha_column.controls.append(captcha_row)

        checkbox = flet.Checkbox(label="Я не робот", value=False, on_change=self.start_quest)
        captcha_row.controls.append(checkbox)

        captcha_image_column = flet.Column(
            alignment=flet.MainAxisAlignment.CENTER,
            horizontal_alignment=flet.CrossAxisAlignment.CENTER,
            spacing=2
        )
        captcha_row.controls.append(captcha_image_column)

        captcha_image = flet.Image(src="images/recaptcha.png", width=30)
        captcha_image_column.controls.append(captcha_image)

        captcha_text = flet.Text(
            value="reCAPTCHA",
            size=10,
            color=flet.Colors.with_opacity(0.6, flet.Colors.ON_SURFACE),
            weight=flet.FontWeight.W_500
        )
        captcha_image_column.controls.append(captcha_text)

        captcha_doc_text = flet.Text(
            value="Конфиденциальность - Условия использования",
            size=10,
            text_align=flet.TextAlign.RIGHT
        )
        main_captcha_column.controls.append(captcha_doc_text)

        return main_captcha_column

    async def start_quest(self, event: flet.ControlEvent):
        event.control.disabled = True
        self.page.update()
        await self.load_next_game()

    async def load_next_game(self):
        if self.games_passed_count >= self.games_to_pass:
            self.finish_sequence()
        else:
            game_func = random.choice(self.available_games)
            self.available_games.remove(game_func)
            self.main_container.content = await game_func()
            self.page.update()

    async def on_game_success(self, e = None):
        self.games_passed_count += 1
        
        self.main_container.content = flet.Column([
            flet.Icon(flet.Icons.CHECK_CIRCLE, color=flet.Colors.GREEN, size=60),
            flet.Text("Неплохо...", size=20, weight=flet.FontWeight.BOLD),
            flet.ProgressBar(width=200, color=flet.Colors.ORANGE)
        ], alignment=flet.MainAxisAlignment.CENTER, horizontal_alignment=flet.CrossAxisAlignment.CENTER)
        self.page.update()

        await asyncio.sleep(1.5)
        await self.load_next_game()

    async def game_slider_hell(self):
        attempts = 0
        slider_txt = flet.Text("Перетяните ровно на 100%", size=14)

        async def on_change(event: flet.ControlEvent):
            nonlocal attempts

            if event.control.value > 95 and attempts < 8:
                attempts += 1
                event.control.value = 10
                slider_txt.value = "Руки из того места растут? Попробуй снова."
                slider_txt.color = flet.Colors.RED
                self.page.update()
            elif event.control.value == 100:
                await self.on_game_success()

        return flet.Column([
            flet.Text("Калибровка моторики", weight=flet.FontWeight.BOLD),
            flet.Divider(),
            slider_txt,
            flet.Slider(
                min=0,
                max=100, 
                divisions=100,
                label="{value}%",
                on_change=on_change
            )
        ])

    async def game_color_confusion(self):
        async def check_answer(event: flet.ControlEvent):
            if event.control.data == "correct":
                await self.on_game_success()
            else:
                event.control.text = "НЕ ТОТ!"
                self.page.update()

        btn1 = flet.ElevatedButton("КРАСНЫЙ", bgcolor=flet.Colors.GREEN, color=flet.Colors.WHITE, on_click=check_answer, data="wrong")
        btn2 = flet.ElevatedButton("ЗЕЛЕНЫЙ", bgcolor=flet.Colors.RED, color=flet.Colors.WHITE, on_click=check_answer, data="correct")
        btn3 = flet.ElevatedButton("СИНИЙ", bgcolor=flet.Colors.BLUE, color=flet.Colors.WHITE, on_click=check_answer, data="wrong")

        buttons = [btn1, btn2, btn3]
        random.shuffle(buttons)

        return flet.Column([
            flet.Text("Тест на внимательность", weight=flet.FontWeight.BOLD),
            flet.Text("Нажми на кнопку красную кнопку", size=12),
            flet.Divider(),
            flet.Row(buttons, alignment=flet.MainAxisAlignment.CENTER)
        ], horizontal_alignment=flet.CrossAxisAlignment.CENTER)

    async def game_impossible_switches(self):
        sw1 = flet.Switch(label="Питание", value=False)
        sw2 = flet.Switch(label="Ядро", value=False)
        sw3 = flet.Switch(label="Охлаждение", value=False)

        async def check_all(event: flet.ControlEvent):
            ctrl = event.control
            if ctrl == sw1 and sw1.value:
                if random.choice([True, False]): sw2.value = False
            elif ctrl == sw2 and sw2.value:
                sw3.value = False
            elif ctrl == sw3 and sw3.value:
                 if sw1.value: sw1.value = False

            self.page.update()

            if sw1.value and sw2.value and sw3.value:
                await self.on_game_success()

        sw1.on_change = check_all
        sw2.on_change = check_all
        sw3.on_change = check_all

        return flet.Column([
            flet.Text("Запуск реактора", weight=flet.FontWeight.BOLD),
            flet.Text("Включите все три системы одновременно.", size=12),
            flet.Divider(),
            flet.Column([sw1, sw2, sw3], alignment=flet.MainAxisAlignment.CENTER)
        ], horizontal_alignment=flet.CrossAxisAlignment.CENTER)

    async def game_runaway_button(self):
        runaway_btn = flet.ElevatedButton("Я робот", on_click=self.on_game_success)
        runaway_stack = flet.Stack([
             flet.Container(content=runaway_btn, top=100, left=100, animate_position=200)
        ], width=300, height=300)
        runaway_fails = 0

        def move_btn(event: flet.ControlEvent):
            nonlocal runaway_fails

            if event.data == "true":
                runaway_stack.controls[0].top = random.randint(0, 250)
                runaway_stack.controls[0].leflet = random.randint(0, 200)
                
                phrases = ["Поймай меня!", "Медленно!", "Упс!", "Мимо!", "Лох!"]
                runaway_btn.text = random.choice(phrases)
                
                runaway_fails += 1
                if runaway_fails > 8:
                    runaway_btn.on_hover = None
                    runaway_btn.text = "Ладно, жми..."
                
                self.page.update()

        runaway_btn.on_hover = move_btn
        runaway_btn.on_click = self.on_game_success
        
        return flet.Column([
            flet.Text("Проверка реакции", weight=flet.FontWeight.BOLD),
            flet.Divider(),
            runaway_stack
        ])

    def finish_sequence(self):
        self.main_container.content = flet.Column([
            flet.Icon(flet.Icons.SENTIMENT_VERY_SATISFIED, color=flet.Colors.BLUE, size=80),
            flet.Text("Вы доказали, что вы человек.", weight=flet.FontWeight.BOLD, size=18),
            flet.Text("Роботы бы не стали терпеть эту херню.", size=12, italic=True),
            flet.ProgressBar(width=100),
        ], horizontal_alignment=flet.CrossAxisAlignment.CENTER)
        self.page.update()

        time.sleep(2)
        self.page.go(self.success_route)