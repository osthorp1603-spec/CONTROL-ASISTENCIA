import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from dao.trabajador_dao import TrabajadorDAO
from dao.asistencia_dao import AsistenciaDAO

class VentanaReportes(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Informe de Asistencias")
        self.geometry("800x550")
        self.configure(bg="white")
        self.focus_force()
        self.grab_set()

        ttk.Label(self, text="Seleccione trabajador:", background="white").pack(pady=(10, 2))
        self.combo_trabajador = ttk.Combobox(self, state="readonly", width=40)
        self.combo_trabajador.pack()

        ttk.Label(self, text="Desde:", background="white").pack(pady=(10, 2))
        self.fecha_inicio = DateEntry(self, width=20, background='darkblue', foreground='white', date_pattern='yyyy-mm-dd')
        self.fecha_inicio.pack()

        ttk.Label(self, text="Hasta:", background="white").pack(pady=(10, 2))
        self.fecha_fin = DateEntry(self, width=20, background='darkblue', foreground='white', date_pattern='yyyy-mm-dd')
        self.fecha_fin.pack()

        ttk.Button(self, text="Consultar", command=self.consultar).pack(pady=10)

        columnas = ("fecha", "hora_entrada", "hora_salida", "horas", "valor_hora", "pago")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings", height=12)
        for col in columnas:
            self.tree.heading(col, text=col.replace("_", " ").capitalize())
            self.tree.column(col, anchor="center", width=110)

        self.tree.pack(pady=10, fill="both", expand=True)

        self.label_total = ttk.Label(self, text="Total horas: 0.00     Total ganado: $0", background="white")
        self.label_total.pack(pady=10)

        self.actualizar_lista()

    def actualizar_lista(self):
        trabajadores = TrabajadorDAO.listar_activos()
        self.combo_trabajador["values"] = [f"{t.id} - {t.nombre}" for t in trabajadores]
        self.combo_trabajador.set('')  # Empieza en blanco

    def consultar(self):
        self.tree.delete(*self.tree.get_children())
        self.label_total.config(text="Total horas: 0.00     Total ganado: $0")

        seleccion = self.combo_trabajador.get()
        if not seleccion:
            return
        trabajador_id = int(seleccion.split(" - ")[0])
        fecha_ini = self.fecha_inicio.get_date().strftime("%Y-%m-%d")
        fecha_fin = self.fecha_fin.get_date().strftime("%Y-%m-%d")

        filas = AsistenciaDAO.obtener_por_rango(trabajador_id, fecha_ini, fecha_fin)

        total_horas = 0
        total_pago = 0

        for fila in filas:
            self.tree.insert("", tk.END, values=(
                fila.fecha,
                fila.hora_entrada,
                fila.hora_salida,
                fila.horas,
                f"${fila.valor_hora:,.0f}".replace(",", "."),
                f"${fila.pago:,.0f}".replace(",", ".")
            ))
            total_horas += fila.horas
            total_pago += fila.pago

        self.label_total.config(text=f"Total horas: {total_horas:.2f}     Total ganado: ${total_pago:,.0f}".replace(",", "."))
