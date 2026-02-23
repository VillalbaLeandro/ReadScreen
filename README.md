# ReadScreen 🔍🔊

Herramienta de escritorio para Windows que captura texto de pantalla, lo traduce al español y lo lee en voz alta — ideal para ayudar a chicos que juegan juegos en inglés como Roblox.

## ¿Qué hace?

1. Presionás **F8** mientras jugás.
2. Seleccionás con el mouse el texto en pantalla.
3. La app extrae el texto (OCR), lo traduce al español y lo **lee en voz alta** automáticamente.

## Requisitos

- **Python 3.12+**
- **Tesseract OCR para Windows** → [Descargar aquí](https://github.com/UB-Mannheim/tesseract/wiki)
- Librerías Python (instalá con pip):
  ```
  pip install pytesseract pillow googletrans==4.0.0-rc1 pyttsx3 keyboard
  ```

## Instalación rápida

```bash
# 1. Clonar el repositorio
git clone https://github.com/VillalbaLeandro/ReadScreen.git
cd ReadScreen

# 2. Instalar dependencias
pip install pytesseract pillow googletrans==4.0.0-rc1 pyttsx3 keyboard

# 3. Verificar ruta de Tesseract en traductor_roblox.py
# (ajustar la línea pytesseract.tesseract_cmd si tu instalación está en otra ruta)

# 4. Ejecutar
python traductor_roblox.py
# — o directamente —
run_mvp.bat
```

## Uso

| Acción | Resultado |
|--------|-----------|
| Presionar **F8** | Activa modo selección (overlay gris) |
| Arrastrar mouse sobre texto | Selecciona el área a leer |
| Soltar el botón | OCR + traducción + voz automáticos |
| **Escape** | Cancela la selección |

## Versiones

| Tag | Descripción |
|-----|------------|
| `v0.1.0` | MVP funcional: OCR + traducción + voz |
| `v0.2.0` | Build portable (sin instalar Python) |
| `v0.3.0` | Mejoras OCR y opciones de voz |

## Estructura del proyecto

```
ReadScreen/
├── traductor_roblox.py   # Script principal
├── run_mvp.bat           # Lanzador rápido para Windows
├── releveamiento.txt     # Relevamiento técnico inicial
└── README.md
```

## Stack técnico

- `pytesseract` + Tesseract OCR — extracción de texto
- `Pillow` (PIL) — captura y procesamiento de imagen
- `googletrans` — traducción automática
- `pyttsx3` — texto a voz nativo Windows
- `keyboard` — hotkey global (F8)
- `tkinter` — UI de selección de área

## Roadmap

- [x] MVP: captura, OCR, traducción y voz
- [ ] Build portable (PyInstaller)
- [ ] Mejora de OCR con preprocesamiento de imagen (OpenCV)
- [ ] Selector de idioma destino
- [ ] Opción de velocidad y voz de TTS

## Licencia

MIT
