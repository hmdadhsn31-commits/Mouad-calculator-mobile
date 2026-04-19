import flet as ft

def main(page: ft.Page):
    page.title = "Calculator Simple"
    page.bgcolor = "#FFFFFF"
    page.window_width = 320
    page.window_height = 500
    page.window_resizable = False

    display = ft.TextField(
        value="",
        text_align=ft.TextAlign.RIGHT,
        read_only=True,
        expand=True,
        bgcolor="#E3F2FD",  # سماوي فاتح
        border_radius=10,
        text_size=28
    )

    expression = ""

    def button_click(e):
        nonlocal expression
        text = e.control.text

        if text == "=":
            try:
                expression = str(eval(expression))
            except:
                expression = "خطأ"
        elif text == "C":
            expression = ""
        else:
            expression += text

        display.value = expression
        page.update()

    def create_button(text, color):
        return ft.ElevatedButton(
            text=text,
            on_click=button_click,
            style=ft.ButtonStyle(
                bgcolor=color,
                color="white",
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
            expand=True,
            height=60
        )

    buttons = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"],
    ]

    grid = ft.Column(spacing=10)

    for row in buttons:
        grid.controls.append(
            ft.Row(
                [create_button(b, "#64B5F6" if b != "=" else "#1976D2") for b in row],
                spacing=10
            )
        )

    clear_button = create_button("C", "#EF5350")

    page.add(
        ft.Column(
            [
                display,
                grid,
                clear_button
            ],
            spacing=15,
            expand=True
        )
    )

ft.app(target=main)
