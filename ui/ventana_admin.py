import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from dao.trabajador_dao import TrabajadorDAO
from dao.tarifa_dao import TarifaDAO
from dao.festivo_dao import FestivoDAO
from ui.ventana_reportes import VentanaReportes
import os
import sys

class VentanaAdministrador(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Administrador")
        self.geometry("300x120")
        self.configure(bg="white")
        self.focus_force()
        self.grab_set()
        self.resizable(False, False)

        # Centrar ventana
        self.update_idletasks()
        width = 300
        height = 120
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        ttk.Label(self, text="INGRESE LA CONTRASEÑA", background="white").pack(pady=10)
        self.entry_pass = ttk.Entry(self, show="*", width=20)
        self.entry_pass.pack()

        ttk.Button(self, text="Entrar", command=self.validar_clave).pack(pady=10)

    def validar_clave(self):
        if self.entry_pass.get() == "0305":
            self.mostrar_contenido()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta.")

    def mostrar_contenido(self):
        for widget in self.winfo_children():
            widget.destroy()

        self.geometry("700x650")
        self.resizable(False, False)

        # === Registro trabajador ===
        tk.Label(self, text="Nombre del trabajador:", font=("Arial", 12), bg="white").place(x=20, y=20)
        self.entry_nombre = tk.Entry(self, font=("Arial", 12))
        self.entry_nombre.place(x=240, y=20)

        tk.Label(self, text="Valor por hora:", font=("Arial", 12), bg="white").place(x=20, y=60)
        self.entry_valor = tk.Entry(self, font=("Arial", 12))
        self.entry_valor.place(x=240, y=60)

        ttk.Button(self, text="Registrar", command=self.registrar_trabajador).place(x=240, y=100)
        ttk.Button(self, text="Eliminar trabajador", command=self.eliminar_trabajador).place(x=360, y=100)

        # === Editar valor por hora ===
        tk.Label(self, text="Trabajador:", font=("Arial", 12), bg="white").place(x=20, y=160)
        self.combo_trabajador = ttk.Combobox(self, state="readonly", width=30)
        self.combo_trabajador.place(x=240, y=160)

        self.actualizar_lista()

        tk.Label(self, text="Nuevo valor por hora:", font=("Arial", 12), bg="white").place(x=20, y=200)
        self.entry_nuevo_valor = tk.Entry(self, font=("Arial", 12))
        self.entry_nuevo_valor.place(x=240, y=200)

        ttk.Button(self, text="Editar valor por hora", command=self.editar_valor).place(x=240, y=240)

        # === Agregar festivo ===
        tk.Label(self, text="Agregar día festivo:", font=("Arial", 12, "bold"), bg="white").place(x=20, y=300)
        self.calendario = DateEntry(self, font=("Arial", 11), width=12, date_pattern='yyyy-mm-dd')
        self.calendario.place(x=240, y=300)
        ttk.Button(self, text="Agregar festivo", command=self.agregar_festivo).place(x=400, y=300)

        # === Valor hora festivo ===
        tk.Label(self, text="Valor hora festivo:", font=("Arial", 12, "bold"), bg="white").place(x=20, y=340)
        self.entry_valor_festivo = tk.Entry(self, font=("Arial", 12))
        self.entry_valor_festivo.place(x=240, y=340)
        # Mostrar valor actual
        valor_actual = TarifaDAO.obtener("festivo").valor
        self.entry_valor_festivo.insert(0, str(valor_actual))
        ttk.Button(self, text="Guardar valor festivo", command=self.guardar_valor_festivo).place(x=400, y=340)

        # === Ver informe ===
        ttk.Button(self, text="Ver informe de asistencias", command=self.abrir_informe).place(x=240, y=400)

    def registrar_trabajador(self):
        nombre = self.entry_nombre.get().strip()
        try:
            valor = float(self.entry_valor.get())
        except ValueError:
            messagebox.showerror("Error", "Valor inválido.")
            return
        if not nombre:
            messagebox.showerror("Error", "Nombre vacío.")
            return
        TrabajadorDAO.agregar(nombre, valor)
        self.entry_nombre.delete(0, tk.END)
        self.entry_valor.delete(0, tk.END)
        self.actualizar_lista()
        messagebox.showinfo("OK", "Trabajador registrado.")

    def eliminar_trabajador(self):
        if not self.combo_trabajador.get():
            return
        trabajador_id = int(self.combo_trabajador.get().split(" - ")[0])
        confirmar = messagebox.askyesno("Confirmar", "¿Eliminar trabajador?")
        if confirmar:
            TrabajadorDAO.eliminar_logico(trabajador_id)
            self.actualizar_lista()
            messagebox.showinfo("OK", "Eliminado.")

    def actualizar_lista(self):
        trabajadores = TrabajadorDAO.listar_activos()
        self.combo_trabajador["values"] = [f"{t.id} - {t.nombre}" for t in trabajadores]
        if trabajadores:
            self.combo_trabajador.current(0)

    def editar_valor(self):
        if not self.combo_trabajador.get():
            return
        try:
            trabajador_id = int(self.combo_trabajador.get().split(" - ")[0])
            nuevo_valor = float(self.entry_nuevo_valor.get())
        except:
            messagebox.showerror("Error", "Entrada inválida.")
            return
        TrabajadorDAO.cambiar_valor_hora(trabajador_id, nuevo_valor)
        self.entry_nuevo_valor.delete(0, tk.END)
        messagebox.showinfo("OK", "Valor actualizado.")

    def guardar_valor_festivo(self):
        try:
            nuevo_valor = float(self.entry_valor_festivo.get())
        except ValueError:
            messagebox.showerror("Error", "Valor inválido.")
            return
        TarifaDAO.actualizar("festivo", nuevo_valor)
        messagebox.showinfo("OK", f"Valor hora festivo actualizado a {nuevo_valor}")

    def agregar_festivo(self):
        fecha = self.calendario.get()
        if fecha:
            FestivoDAO.agregar(fecha)
            messagebox.showinfo("OK", "Festivo agregado.")

    def abrir_informe(self):
        VentanaReportes(self)
