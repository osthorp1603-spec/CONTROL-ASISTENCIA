import tkinter as tk
from tkinter import ttk, messagebox
from dao.trabajador_dao import TrabajadorDAO
from dao.asistencia_dao import AsistenciaDAO
from dao.festivo_dao import FestivoDAO
from datetime import datetime

class VentanaTrabajador(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Modo Colaborador")
        self.geometry("400x350")
        self.config(bg="white")
        self.resizable(False, False)
        self.focus_force()
        self.grab_set()

        # ===================== CENTRAR VENTANA =====================
        self.update_idletasks()
        width = 400
        height = 350
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        # ===================== ETIQUETA SUPERIOR =====================
        tk.Label(self, text="SELECCIONA TU NOMBRE:", font=("sans", 12), bg="white").place(x=110, y=20)

        # ===================== COMBOBOX DE TRABAJADORES =====================
        self.combo = ttk.Combobox(self, font=("sans", 14), state="readonly")
        self.combo.place(x=80, y=60, width=240, height=25)
        self.cargar_trabajadores()

        # ===================== BOTÓN CHECK IN =====================
        self.btn_entrada = tk.Button(
            self,
            text="CHECK IN",
            font="sans 12 bold",
            bg="#58eb28",
            width=15,
            command=lambda: self.registrar("entrada")
        )
        self.btn_entrada.place(x=140, y=159, width=120, height=50)

        # ===================== BOTÓN CHECK OUT =====================
        self.btn_salida = tk.Button(
            self,
            text="CHECK OUT",
            font="sans 12 bold",
            bg="#ee4646",
            fg="white",
            width=15,
            command=lambda: self.registrar("salida")
        )
        self.btn_salida.place(x=140, y=270, width=120, height=50)

    # ===================== CARGAR LISTA TRABAJADORES =====================
    def cargar_trabajadores(self):
        trabajadores = TrabajadorDAO.listar_activos()
        nombres = [t.nombre for t in trabajadores]
        self.ids = {t.nombre: t.id for t in trabajadores}

        self.combo["values"] = nombres
        self.combo.set('')  # Empieza en blanco

    # ===================== REGISTRAR ASISTENCIA =====================
    def registrar(self, tipo):
        nombre = self.combo.get()
        if not nombre:
            messagebox.showwarning("Atención", "Selecciona un trabajador.")
            return

        trabajador_id = self.ids[nombre]
        hoy = datetime.now().strftime("%Y-%m-%d")

        # ===================== VALIDAR SECUENCIA =====================
        ultimo = AsistenciaDAO.obtener_ultimo_tipo(trabajador_id, hoy)

        if tipo == "entrada":
            if ultimo == "entrada":
                messagebox.showwarning("Ya registrado", f"{nombre} ya hizo CHECK IN hoy.")
                return
        elif tipo == "salida":
            if ultimo != "entrada":
                messagebox.showerror("Error", f"{nombre} debe hacer CHECK IN antes de CHECK OUT.")
                return

        # ===================== REGISTRAR EN BD =====================
        # Se usa automáticamente la tabla de festivos y domingos
        AsistenciaDAO.registrar(trabajador_id, tipo)

        # ===================== MENSAJES =====================
        if tipo == "entrada":
            messagebox.showinfo("Check-In", f"Bienvenido, {nombre}!")
        else:
            messagebox.showinfo("Check-Out", f"Gracias, {nombre}!")

        # ===================== CIERRA VENTANA =====================
        self.destroy()
