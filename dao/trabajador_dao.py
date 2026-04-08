# dao/trabajador_dao.py

from database.conexion import obtener_conexion
from modelos.trabajador_model import Trabajador

class TrabajadorDAO:
    @staticmethod
    def agregar(nombre, valor_hora):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO trabajadores (nombre, valor_hora, estado) VALUES (?, ?, 'activo')", (nombre, valor_hora))
        conn.commit()
        conn.close()

    @staticmethod
    def listar_activos():
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, valor_hora, estado FROM trabajadores WHERE estado = 'activo'")
        filas = cursor.fetchall()
        conn.close()
        return [Trabajador(*fila) for fila in filas]

    @staticmethod
    def cambiar_valor_hora(trabajador_id, nuevo_valor):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("UPDATE trabajadores SET valor_hora = ? WHERE id = ?", (nuevo_valor, trabajador_id))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar_logico(trabajador_id):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("UPDATE trabajadores SET estado = 'inactivo' WHERE id = ?", (trabajador_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener_valor_hora(trabajador_id):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT valor_hora FROM trabajadores WHERE id = ?", (trabajador_id,))
        fila = cursor.fetchone()
        conn.close()
        return fila[0] if fila else 0
