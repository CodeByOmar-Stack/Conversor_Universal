# Instrucciones para crear el ejecutable

## Windows (.exe)

### Requisitos previos
- Python 3.7 o superior instalado
- Todas las dependencias instaladas (`pip install -r requirements.txt`)

### Pasos para crear el .exe

1. Instalar PyInstaller (si no está instalado):
```bash
pip install pyinstaller
```

2. Ejecutar PyInstaller con el archivo spec:
```bash
pyinstaller ConversorUniversal.spec
```

3. El ejecutable se generará en la carpeta `dist/ConversorUniversal.exe`

### Notas importantes
- El ejecutable incluye todas las dependencias necesarias
- **IMPORTANTE**: FFmpeg y Pandoc NO están incluidos en el .exe
  - Para conversiones de video/audio, el usuario debe instalar FFmpeg
  - Para conversiones de documentos avanzadas, el usuario debe instalar Pandoc
- El ejecutable es portable y puede copiarse a cualquier PC con Windows

### Distribución
El archivo `ConversorUniversal.exe` puede distribuirse directamente.
Tamaño aproximado: 100-150 MB (incluye Python y todas las librerías)

---

## Linux (ejecutable)

### Opción 1: PyInstaller en Linux

1. En un sistema Linux, instalar dependencias:
```bash
pip install -r requirements.txt
pip install pyinstaller
```

2. Crear el ejecutable:
```bash
pyinstaller --onefile --windowed --name ConversorUniversal main.py
```

3. El ejecutable estará en `dist/ConversorUniversal`

### Opción 2: Script de instalación

Crear un script `install.sh`:
```bash
#!/bin/bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

---

## Dependencias externas opcionales

### FFmpeg (para conversiones de video/audio)
- **Windows**: Descargar de https://ffmpeg.org/download.html
- **Linux**: `sudo apt install ffmpeg` (Ubuntu/Debian)

### Pandoc (para conversiones de documentos)
- **Windows**: Descargar de https://pandoc.org/installing.html
- **Linux**: `sudo apt install pandoc` (Ubuntu/Debian)
