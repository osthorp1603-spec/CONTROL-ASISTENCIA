from database.conexion import obtener_conexion

def crear_tablas_si_no_existen():
    conn = obtener_conexion()
    cursor = conn.cursor()

    # Tabla trabajadores
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trabajadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            valor_hora REAL NOT NULL,
            estado TEXT DEFAULT 'activo'
        )
    """)

    # Tabla asistencias con nuevos campos: horas, valor_hora, pago
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asistencias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trabajador_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            tipo TEXT NOT NULL,  -- entrada o salida
            marcado_festivo INTEGER DEFAULT 0,
            horas REAL DEFAULT 0,
            valor_hora REAL DEFAULT 0,
            pago REAL DEFAULT 0,
            FOREIGN KEY(trabajador_id) REFERENCES trabajadores(id)
        )
    """)

    # Tabla festivos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS festivos (
            fecha TEXT PRIMARY KEY
        )
    """)

    # Tabla tarifas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarifas (
            tipo TEXT PRIMARY KEY,
            valor REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def insertar_tarifas_por_defecto():
    conn = obtener_conexion()
    cursor = conn.cursor()

    cursor.execute("INSERT OR IGNORE INTO tarifas (tipo, valor) VALUES (?, ?)", ("normal", 5000))
    cursor.execute("INSERT OR IGNORE INTO tarifas (tipo, valor) VALUES (?, ?)", ("festivo", 7000))

    conn.commit()
    conn.close()


def inicializar_bd():
    """
    Esta función debe llamarse UNA VEZ al iniciar el programa (desde main.py)
    para asegurarse de que:
    - Las tablas existen
    - Las tarifas base están cargadas
    """
    crear_tablas_si_no_existen()
    insertar_tarifas_por_defecto()
