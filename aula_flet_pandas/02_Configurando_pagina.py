import flet as ft

def main(page: ft.Page):
    page.title = "Configurações da Página"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30
    page.spacing = 20
    page.bgcolor = ft.Colors.GREY_100
    page.window.width = 900
    page.window.height = 600
    
    page.add(
        ft.Text("Aprendendo Flet", size = 30,
                weight = ft.FontWeight.BOLD,
                color = ft.Colors.PINK),
        ft.Text(
            "Desenvolvimento de Interfaces com Python", size = 20
        )
    )
    
ft.run(main)