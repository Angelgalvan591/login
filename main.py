import flet as ft

def main(page: ft.Page):
    page.title = "Login Page"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = ft.Colors.BLUE_200
    page.theme = ft.Theme(font_family="Roboto")

    show_password = ft.Ref[ft.TextField]()

    def toggle_password(e):
        show_password.current.password = not show_password.current.password
        page.update()

    username = ft.TextField(
        label="Usuario",
        width=200,
        prefix_icon=ft.Icons.ACCOUNT_CIRCLE,
        color=ft.Colors.BLACK,       # texto negro
        label_style=ft.TextStyle(color=ft.Colors.BLACK),
    )
    email = ft.TextField(
        label="Correo electrónico",
        width=200,
        prefix_icon=ft.Icons.MARK_EMAIL_UNREAD,
        color=ft.Colors.BLACK,
        label_style=ft.TextStyle(color=ft.Colors.BLACK),
    )
    password = ft.TextField(
        ref=show_password,
        label="contraseña",
        width=200,
        password=True,
        prefix_icon=ft.Icons.PASSWORD,
        suffix=ft.IconButton(
            icon=ft.Icons.REMOVE_RED_EYE,
            on_click=toggle_password,
        ),
        color=ft.Colors.BLACK,
        label_style=ft.TextStyle(color=ft.Colors.BLACK),
    )
    status = ft.Text(value="", color=ft.Colors.RED)

    def close_dialog(e):
        page.dialog.open = False
        page.update()

    def login(e):
        if username.value == "admin" and password.value == "1234":
            page.dialog = ft.AlertDialog(
                title=ft.Text("inicio exitoso"),
                content=ft.Text("bienvenido admin!"),
                actions=[ft.TextButton("OK", on_click=close_dialog)],
            )
            page.dialog.open = True
            status.value = "inicio de sesión exitoso!"
            status.color = ft.Colors.GREEN
        else:
            page.dialog = ft.AlertDialog(
                title=ft.Text("inicio de sesión fallido"),
                content=ft.Text("usuario o contraseña incorrectos."),
                actions=[ft.TextButton("OK", on_click=close_dialog)],
            )
            page.dialog.open = True
            status.value = "inicio de sesión fallido!"
            status.color = ft.Colors.RED
        page.update()

    login_button = ft.Button(
        content=ft.Text("iniciar sesión", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
        width=200,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.BLUE,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        on_click=login,
    )

    page.add(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.LOCK_OPEN, size=32, color=ft.Colors.BLACK),
                        ft.Text("Login XD", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                username,
                email,
                password,
                login_button,
                status,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

ft.app(target=main)