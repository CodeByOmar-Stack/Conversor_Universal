import flet as ft
from ui.app_layout import ConverterApp

def main(page: ft.Page):
    page.title = "Conversor Universal"
    page.theme_mode = ft.ThemeMode.LIGHT
    
    def toggle_theme(e):
        page.theme_mode = (
            ft.ThemeMode.DARK 
            if page.theme_mode == ft.ThemeMode.LIGHT 
            else ft.ThemeMode.LIGHT
        )
        theme_btn.icon = (
            ft.Icons.DARK_MODE 
            if page.theme_mode == ft.ThemeMode.LIGHT 
            else ft.Icons.LIGHT_MODE
        )
        page.update()
    
    theme_btn = ft.IconButton(
        icon=ft.Icons.DARK_MODE,
        tooltip="Cambiar tema",
        on_click=toggle_theme
    )
    
    page.appbar = ft.AppBar(
        title=ft.Text("Conversor Universal"),
        center_title=True,
        actions=[theme_btn]
    )
    
    app = ConverterApp(page)
    page.add(app)

if __name__ == "__main__":
    ft.app(main)
