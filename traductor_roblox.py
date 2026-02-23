import os
import threading
import tkinter as tk

import keyboard
import pyttsx3
import pytesseract
from googletrans import Translator
from PIL import ImageGrab, ImageOps


# Ajusta esta ruta si tu instalacion de Tesseract esta en otra ubicacion
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


class AreaSelector:
    def __init__(self, root, on_selected, on_cancel):
        self.root = root
        self.on_selected = on_selected
        self.on_cancel = on_cancel

        self.start_x = None
        self.start_y = None
        self.rect_id = None

        self.overlay = tk.Toplevel(root)
        self.overlay.attributes("-fullscreen", True)
        self.overlay.attributes("-topmost", True)
        self.overlay.attributes("-alpha", 0.28)
        self.overlay.configure(bg="#666666")
        self.overlay.config(cursor="cross")

        self.canvas = tk.Canvas(self.overlay, bg="#666666", highlightthickness=0, cursor="cross")
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<ButtonPress-1>", self._on_button_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_button_release)
        self.overlay.bind("<Escape>", self._on_escape)

        self.overlay.focus_force()

    def _on_button_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.rect_id = self.canvas.create_rectangle(
            self.start_x,
            self.start_y,
            self.start_x,
            self.start_y,
            outline="#ff3333",
            width=2,
        )

    def _on_drag(self, event):
        if self.rect_id is not None and self.start_x is not None and self.start_y is not None:
            self.canvas.coords(self.rect_id, self.start_x, self.start_y, event.x, event.y)

    def _on_button_release(self, event):
        if self.start_x is None or self.start_y is None:
            self._close()
            self.on_cancel()
            return

        x1 = self.overlay.winfo_rootx() + self.start_x
        y1 = self.overlay.winfo_rooty() + self.start_y
        x2 = self.overlay.winfo_rootx() + event.x
        y2 = self.overlay.winfo_rooty() + event.y

        left = min(x1, x2)
        top = min(y1, y2)
        right = max(x1, x2)
        bottom = max(y1, y2)

        self._close()
        self.on_selected((left, top, right, bottom))

    def _on_escape(self, _event):
        self._close()
        self.on_cancel()

    def _close(self):
        if self.overlay.winfo_exists():
            self.overlay.destroy()


class RobloxNarratorMVP:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()

        self.translator = Translator()
        self.tts_engine = pyttsx3.init()
        self.tts_lock = threading.Lock()

        self.state_lock = threading.Lock()
        self.busy = False

    def start(self):
        self._validate_setup()

        keyboard.add_hotkey("f8", self._on_hotkey)
        print("App lista. Presiona F8 para seleccionar texto en pantalla. Esc cancela seleccion.")
        self.root.mainloop()

    def _validate_setup(self):
        if not os.path.exists(TESSERACT_PATH):
            raise FileNotFoundError(
                f"No se encontro Tesseract en: {TESSERACT_PATH}. Ajusta TESSERACT_PATH en el script."
            )

    def _on_hotkey(self):
        self.root.after(0, self._begin_selection)

    def _begin_selection(self):
        with self.state_lock:
            if self.busy:
                print("Ocupado: espera a que termine el proceso actual.")
                return
            self.busy = True

        AreaSelector(
            root=self.root,
            on_selected=self._process_selection,
            on_cancel=self._cancel_selection,
        )

    def _cancel_selection(self):
        with self.state_lock:
            self.busy = False
        print("Seleccion cancelada.")

    def _process_selection(self, bbox):
        left, top, right, bottom = bbox
        if right - left < 20 or bottom - top < 20:
            with self.state_lock:
                self.busy = False
            print("Area muy pequena. Intenta seleccionar una zona mas grande.")
            return

        worker = threading.Thread(target=self._ocr_translate_speak, args=(bbox,), daemon=True)
        worker.start()

    def _ocr_translate_speak(self, bbox):
        try:
            capture = ImageGrab.grab(bbox=bbox)

            processed = ImageOps.grayscale(capture)
            processed = ImageOps.autocontrast(processed)
            processed = processed.resize((processed.width * 2, processed.height * 2))

            text = pytesseract.image_to_string(processed, config="--psm 6")
            text = text.strip()

            if not text:
                print("No se detecto texto en la seleccion.")
                return

            try:
                translated = self.translator.translate(text, dest="es").text
            except Exception as translate_error:
                print(f"Fallo traduccion, se leera texto original: {translate_error}")
                translated = text

            print(f"Original: {text}")
            print(f"Traduccion: {translated}")

            with self.tts_lock:
                self.tts_engine.say(translated)
                self.tts_engine.runAndWait()

        except Exception as e:
            print(f"Error durante el proceso: {e}")
        finally:
            with self.state_lock:
                self.busy = False


if __name__ == "__main__":
    app = RobloxNarratorMVP()
    app.start()
