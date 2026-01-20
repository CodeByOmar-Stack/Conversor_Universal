import flet as ft
import os
from converters import utils
from converters.image_converter import convert_image
from converters.video_converter import convert_media
from converters.doc_converter import convert_document
from converters.archive_converter import convert_archive
import threading
from tkinter import filedialog
import tkinter as tk

def get_file_size(file_path):
    """Get file size in human-readable format."""
    size_bytes = os.path.getsize(file_path)
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"

class FileItem(ft.Container):
    def __init__(self, file_path, remove_callback, output_dir=None):
        super().__init__()
        self.file_path = file_path
        self.remove_callback = remove_callback
        self.file_name = os.path.basename(file_path)
        self.category = utils.get_file_category(file_path)
        self.target_formats = utils.get_supported_target_formats(self.category)
        self.status = "pending"
        self.output_dir = output_dir
        
        # Container properties
        self.padding = 10
        self.border = ft.border.all(1, "outline")
        self.border_radius = 5
        self.bgcolor = "surfacevariant"

        # Get file size
        file_size = get_file_size(file_path)

        # Controls
        self.format_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(fmt) for fmt in self.target_formats],
            value=self.target_formats[0] if self.target_formats else None,
            width=100,
            disabled=not self.target_formats
        )
        self.status_icon = ft.Icon(ft.Icons.CIRCLE_OUTLINED, color="grey")
        self.progress_ring = ft.ProgressRing(width=20, height=20, visible=False)
        self.download_btn = ft.IconButton(
            icon=ft.Icons.FOLDER_OPEN, 
            tooltip="Abrir carpeta", 
            visible=False,
            on_click=self.open_folder
        )
        self.output_path = None

        self.content = ft.Row(
            controls=[
                ft.Icon(ft.Icons.INSERT_DRIVE_FILE),
                ft.Column(
                    controls=[
                        ft.Text(self.file_name, weight="bold"),
                        ft.Text(f"Tipo: {self.category} • {file_size}", size=12, color="grey")
                    ],
                    expand=True
                ),
                ft.Text("Convertir a:"),
                self.format_dropdown,
                self.status_icon,
                self.progress_ring,
                self.download_btn,
                ft.IconButton(ft.Icons.DELETE, on_click=lambda _: self.remove_callback(self))
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

    def set_processing(self):
        self.status = "processing"
        self.status_icon.visible = False
        self.progress_ring.visible = True
        self.format_dropdown.disabled = True
        self.update()

    def set_done(self, output_path):
        self.status = "done"
        self.output_path = output_path
        self.status_icon.name = ft.Icons.CHECK_CIRCLE
        self.status_icon.color = "green"
        self.status_icon.visible = True
        self.progress_ring.visible = False
        self.download_btn.visible = True
        self.update()

    def set_error(self, error_msg):
        self.status = "error"
        self.status_icon.name = ft.Icons.ERROR
        self.status_icon.color = "red"
        self.status_icon.tooltip = error_msg
        self.status_icon.visible = True
        self.progress_ring.visible = False
        self.format_dropdown.disabled = False
        self.update()

    def open_folder(self, _):
        if self.output_path:
            folder = os.path.dirname(self.output_path)
            os.startfile(folder)

    def convert(self):
        if not self.format_dropdown.value:
            return

        self.set_processing()
        
        target_fmt = self.format_dropdown.value.replace('.', '')
        
        def run_conversion():
            try:
                # Determine output directory
                if self.output_dir:
                    filename = os.path.splitext(os.path.basename(self.file_path))[0]
                    output_filename = f"{filename}_converted.{target_fmt.lower()}"
                    temp_output = os.path.join(self.output_dir, output_filename)
                else:
                    temp_output = None
                
                # Perform conversion
                out = None
                if self.category == 'image':
                    out = convert_image(self.file_path, target_fmt)
                elif self.category == 'video':
                    out = convert_media(self.file_path, target_fmt, is_video=True)
                elif self.category == 'audio':
                    out = convert_media(self.file_path, target_fmt, is_video=False)
                elif self.category == 'document':
                    out = convert_document(self.file_path, target_fmt)
                elif self.category == 'archive':
                    out = convert_archive(self.file_path, target_fmt)
                
                # Move to custom output directory if specified
                if out and self.output_dir and temp_output:
                    import shutil
                    if os.path.exists(temp_output):
                        os.remove(temp_output)
                    shutil.move(out, temp_output)
                    out = temp_output
                
                if out:
                    self.set_done(out)
            except Exception as e:
                self.set_error(str(e))

        threading.Thread(target=run_conversion, daemon=True).start()


class ConverterApp(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.main_page = page
        self.expand = True
        self.padding = 20
        self.output_directory = None
        
        self.files_list = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO)
        
        # Output directory display
        self.output_dir_text = ft.Text(
            "Carpeta de destino: Misma carpeta que el archivo original",
            size=12,
            italic=True
        )
        
        # Build content
        self.content = ft.Column(
            controls=[
                ft.Text("Panel de Conversión", size=24, weight="bold"),
                ft.Divider(),
                ft.Row(
                    controls=[
                        ft.ElevatedButton(
                            "Seleccionar Archivos", 
                            icon=ft.Icons.UPLOAD_FILE, 
                            on_click=self.pick_files
                        ),
                        ft.ElevatedButton(
                            "Carpeta de Destino",
                            icon=ft.Icons.FOLDER_OUTLINED,
                            on_click=self.pick_output_directory
                        ),
                        ft.FilledButton(
                            "Convertir Todo", 
                            icon=ft.Icons.PLAY_ARROW,
                            on_click=self.convert_all
                        ),
                        ft.IconButton(
                            icon=ft.Icons.DELETE_SWEEP, 
                            tooltip="Limpiar todo",
                            on_click=self.clear_all
                        )
                    ]
                ),
                self.output_dir_text,
                ft.Divider(),
                ft.Container(
                    content=self.files_list,
                    expand=True,
                    padding=10
                )
            ],
            expand=True
        )

    def pick_output_directory(self, e):
        """Select output directory for converted files."""
        root = tk.Tk()
        root.withdraw()
        root.wm_attributes('-topmost', 1)
        
        directory = filedialog.askdirectory(title="Seleccionar carpeta de destino")
        
        root.destroy()
        
        if directory:
            self.output_directory = directory
            self.output_dir_text.value = f"Carpeta de destino: {directory}"
        else:
            self.output_directory = None
            self.output_dir_text.value = "Carpeta de destino: Misma carpeta que el archivo original"
        
        self.output_dir_text.update()

    def pick_files(self, e):
        """Use tkinter file dialog to select files."""
        root = tk.Tk()
        root.withdraw()
        root.wm_attributes('-topmost', 1)
        
        file_paths = filedialog.askopenfilenames(
            title="Seleccionar archivos",
            filetypes=[("Todos los archivos", "*.*")]
        )
        
        root.destroy()
        
        if file_paths:
            for file_path in file_paths:
                if not any(c.file_path == file_path for c in self.files_list.controls):
                    self.files_list.controls.append(
                        FileItem(file_path, self.remove_file, self.output_directory)
                    )
            self.files_list.update()

    def remove_file(self, item):
        self.files_list.controls.remove(item)
        self.files_list.update()

    def clear_all(self, _):
        self.files_list.controls.clear()
        self.files_list.update()

    def convert_all(self, _):
        # Update output directory for all items
        for control in self.files_list.controls:
            if isinstance(control, FileItem):
                control.output_dir = self.output_directory
                if control.status != "done":
                    control.convert()
