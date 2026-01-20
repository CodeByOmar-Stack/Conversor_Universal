import flet as ft

def main(page: ft.Page):
    page.title = "Icon Test"
    
    try:
        # Test icon access
        icon1 = ft.Icons.UPLOAD_FILE
        icon2 = ft.Icons.FOLDER_OPEN
        icon3 = ft.Icons.DELETE
        
        page.add(
            ft.Text("Icons loaded successfully!"),
            ft.Icon(icon1),
            ft.Icon(icon2),
            ft.Icon(icon3)
        )
    except Exception as e:
        page.add(ft.Text(f"Error: {str(e)}"))

if __name__ == "__main__":
    ft.app(main)
