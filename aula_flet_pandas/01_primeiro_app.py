import flet as ft


def main(page: ft.Page):
    page.title = "Minha primeira aplicação"
    page.add(
        ft.Text("Olá, Mundo!")
    )


ft.run(main)
