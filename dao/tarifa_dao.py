# dao/tarifa_dao.py

from database.conexion import obtener_conexion
from modelos.tarifa_model import Tarifa

class TarifaDAO:
    @staticmethod
    def actualizar(tipo, valor):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("UPDATE tarifas SET valor = ? WHERE tipo = ?", (valor, tipo))
        conn.commit()
        conn.close()

    @staticmethod
    def obtener(tipo):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT tipo, valor FROM tarifas WHERE tipo = ?", (tipo,))
        fila = cursor.fetchone()
        conn.close()
        return Tarifa(*fila) if fila else None
