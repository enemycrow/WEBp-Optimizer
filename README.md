# 🖼️ Generador Responsive de Imágenes (Python + Tkinter)

Este script en Python permite redimensionar automáticamente todas las imágenes dentro de una carpeta (y sus subcarpetas), generando versiones optimizadas para distintos tamaños de pantalla. Ideal para sitios web responsivos que usan `srcset` y `sizes`.

---

## 🚀 ¿Qué hace?

✅ Permite **elegir gráficamente una carpeta** desde el explorador de Windows  
✅ Recorre todas las subcarpetas (carpetas anidadas)  
✅ Genera imágenes en tres tamaños: `400w`, `800w`, `1200w`  
✅ Guarda los resultados en una carpeta `responsive/` con la misma estructura  
✅ Optimiza las imágenes en formato `.webp`  
✅ Compatible con `.jpg`, `.jpeg`, `.png`, `.webp`

---

## 🧰 Requisitos

Instala las dependencias con:

```bash
pip install pillow
```

> 📝 `tkinter` ya viene instalado por defecto en la mayoría de las instalaciones de Python en Windows. Si no lo tienes, puedes instalarlo desde tu gestor de paquetes o usar `python -m tkinter` para verificarlo.

---

## 📂 Estructura esperada

Supongamos que seleccionas la carpeta `img/` con esta estructura:

```
img/
├── hero.webp
├── fondo.png
└── galeria/
    ├── gato.jpg
    └── perro.jpeg
```

El script generará:

```
img/
└── responsive/
    ├── hero-400.webp
    ├── hero-800.webp
    ├── hero-1200.webp
    ├── fondo-400.webp
    └── galeria/
        ├── gato-400.webp
        ├── gato-800.webp
        └── perro-1200.webp
```

---

## 🧠 ¿Para qué sirve?

Estas versiones optimizadas se pueden usar en tu HTML para mejorar el rendimiento móvil, como por ejemplo:

```html
<img
  src="img/responsive/hero-800.webp"
  srcset="
    img/responsive/hero-400.webp 400w,
    img/responsive/hero-800.webp 800w,
    img/responsive/hero-1200.webp 1200w"
  sizes="(max-width: 600px) 100vw, 800px"
  alt="Imagen hero"
  fetchpriority="high"
/>
```

---

## 🖱️ ¿Cómo se usa?

1. Haz doble clic en `generar_responsive_tk.py`
2. Elige una carpeta que contenga imágenes
3. Espera a que termine (verás los archivos en consola)
4. Las imágenes optimizadas estarán en `responsive/` dentro de la misma estructura

---

## 🛠️ Autor

Hecho con cariño por enemycrow.  
Siéntete libre de modificarlo, mejorarlo o integrarlo a tu flujo web.

---
