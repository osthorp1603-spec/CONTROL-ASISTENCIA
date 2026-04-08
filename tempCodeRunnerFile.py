# main.py

import tkinter as tk
from tkinter import messagebox
from ui.ventana_colaborador import abrir_ventana_trabajador
from ui.ventana_admin import VentanaAdministrador
from PIL import Image, ImageTk
import os
import sys

# Función compatible con PyInstaller
def rutas(rel_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, rel_path)

def main():
    ventana = tk.Tk()
    ventana.title("CONTROL DE ASISTENCIA V1")
    ventana.config(bg="#c6d9e3")
    ventana.resizable(False, False)

    # Icono
    ruta_icono = rutas("icono.ico")
    try:
        ventana.iconbitmap(ruta_icono)
    except Exception as e:
        print(f"No se pudo cargar el ícono: {e}")

    # Centrado
    ancho_ventana = 700
    alto_ventana = 480
    ventana.update_idletasks()
    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()
    x = (ancho_pantalla // 2) - (ancho_ventana // 2)
    y = (alto_pantalla // 2) - (alto_ventana // 2)
    ventana.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")

    # Título
    titulo = tk.Label(ventana, text="CONTROL DE ASISTENCIA", font=("Arial", 16, "bold"), bg="#c6d9e3")
    titulo.pack(pady=20)

    # Botones
    btn_trabajador = tk.Button(ventana, bg="violet red", fg="white", text="COLABORADOR", font="sans 12 bold",
                               command=abrir_ventana_trabajador)
    btn_trabajador.place(x=400, y=100, width=180, height=50)

    btn_admin = tk.Button(ventana, bg="#42BD67", fg="white", text="ADMINISTRADOR", font="sans 12 bold",
                          command=lambda: VentanaAdministrador(ventana))
    btn_admin.place(x=400, y=270, width=180, height=50)

    # Logo
    ruta_logo = rutas("imagenes/logolocal.png")
    try:
        imagen_original = Image.open(ruta_logo)
        imagen_redimensionada = imagen_original.resize((200, 200))
        logo_img = ImageTk.PhotoImage(imagen_redimensionada)

        logo_label = tk.Label(ventana, image=logo_img, bg="#c6d9e3")
        logo_label.image = logo_img
        logo_label.place(x=80, y=115)
    except Exception as e:
        print(f"No se pudo cargar la imagen del logo: {e}")

    # Footer
    copyright_label = tk.Label(
        ventana,
        text="© 2025 MorliGiftstore. Todos los derechos reservados",
        font=("Arial", 10, "bold"),
        bg="#c6d9e3",
        fg="gray"
    )
    copyright_label.place(x=180, y=420)

    ventana.mainloop()

if __name__ == "__main__":
    main()
