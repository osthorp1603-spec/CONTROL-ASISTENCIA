# dao/festivo_dao.py

from database.conexion import obtener_conexion
from modelos.festivo_model import Festivo
from datetime import datetime

class FestivoDAO:
    @staticmethod
    def agregar(fecha):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO festivos (fecha) VALUES (?)", (fecha,))
        conn.commit()
        conn.close()

    @staticmethod
    def es_festivo(fecha):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM festivos WHERE fecha = ?", (fecha,))
        if cursor.fetchone():
            conn.close()
            return True
        # También es festivo si es domingo
        dia = datetime.strptime(fecha, "%Y-%m-%d").weekday()
        conn.close()
        return dia == 6  # 6 = domingo
