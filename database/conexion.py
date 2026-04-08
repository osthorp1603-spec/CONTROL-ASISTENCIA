# database/conexion.py

import sqlite3
import os
import sys

# =========================================================
#   RUTA COMPATIBLE CON PYINSTALLER (EXE) Y MODO NORMAL
# =========================================================

def obtener_ruta_base():
    """
    Devuelve la ruta base del proyecto.
    Si está empaquetado con PyInstaller, usa sys._MEIPASS.
    Si no, usa la carpeta actual del script.
    """
    try:
        base_path = sys._MEIPASS  # type: ignore
    except AttributeError:
        base_path = os.path.abspath(".")
    return base_path


def obtener_ruta_db():
    """
    Devuelve la ruta completa al archivo de base de datos,
    dentro de la carpeta /db.
    """
    base = obtener_ruta_base()
    ruta_db_dir = os.path.join(base, "db")

    # Aseguramos que exista la carpeta /db en modo normal.
    # En el exe, PyInstaller ya la lleva empacada.
    if not os.path.exists(ruta_db_dir):
        os.makedirs(ruta_db_dir, exist_ok=True)

    return os.path.join(ruta_db_dir, "asistencia.db")


# =========================================================
#         CONEXIÓN GENERAL PARA USAR EN LOS DAO
# =========================================================

def obtener_conexion():
    """
    Devuelve una conexión nueva a la base de datos.
    Los DAO llamarán a esta función cada vez que necesiten
    acceder a la BD.
    """
    ruta = obtener_ruta_db()
    conn = sqlite3.connect(ruta)
    return conn
