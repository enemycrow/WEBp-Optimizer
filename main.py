import os
from tkinter import Tk, filedialog
from PIL import Image

# Ocultar ventana principal de Tkinter
root = Tk()
root.withdraw()

# Seleccionar carpeta
input_folder = filedialog.askdirectory(title="Selecciona la carpeta de imágenes")
if not input_folder:
    print("❌ No se seleccionó ninguna carpeta.")
    exit()

# Configuración
output_folder = os.path.join(input_folder, "responsive")
sizes = [400, 800, 1200]
valid_extensions = [".jpg", ".jpeg", ".png", ".webp"]

# Recorre carpetas y subcarpetas
for dirpath, dirnames, filenames in os.walk(input_folder):
    for filename in filenames:
        name, ext = os.path.splitext(filename)
        if ext.lower() not in valid_extensions:
            continue

        input_path = os.path.join(dirpath, filename)

        # Ruta relativa desde la carpeta base
        relative_dir = os.path.relpath(dirpath, input_folder)
        output_subfolder = os.path.join(output_folder, relative_dir)
        os.makedirs(output_subfolder, exist_ok=True)

        try:
            img = Image.open(input_path)
            for width in sizes:
                ratio = width / img.width
                height = int(img.height * ratio)
                resized_img = img.resize((width, height), Image.LANCZOS)

                output_name = f"{name}-{width}.webp"
                output_path = os.path.join(output_subfolder, output_name)

                resized_img.save(output_path, format="WEBP", quality=85)
                print(f"✅ Guardado: {output_path}")
        except Exception as e:
            print(f"⚠️ Error al procesar {input_path}: {e}")

print("\n✅ ¡Listo! Las imágenes han sido redimensionadas.")
input("\nPresiona Enter para salir...")
