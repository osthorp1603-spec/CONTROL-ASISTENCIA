from database.conexion import obtener_conexion
from modelos.asistencia_model import Asistencia
from dao.trabajador_dao import TrabajadorDAO
from dao.tarifa_dao import TarifaDAO
from dao.festivo_dao import FestivoDAO
from datetime import datetime

class AsistenciaDAO:
    @staticmethod
    def registrar(trabajador_id, tipo):
        conn = obtener_conexion()
        cursor = conn.cursor()
        fecha = datetime.now().strftime("%Y-%m-%d")
        hora = datetime.now().strftime("%H:%M:%S")

        horas = 0
        valor_hora = 0
        pago = 0
        marcado_festivo = 0

        if tipo == "salida":
            # Obtener última entrada del día
            cursor.execute("""
                SELECT id, hora FROM asistencias
                WHERE trabajador_id = ? AND fecha = ? AND tipo='entrada'
                ORDER BY hora DESC LIMIT 1
            """, (trabajador_id, fecha))
            fila = cursor.fetchone()
            if fila:
                id_entrada, hora_entrada = fila
                dt_entrada = datetime.strptime(f"{fecha} {hora_entrada}", "%Y-%m-%d %H:%M:%S")
                dt_salida = datetime.strptime(f"{fecha} {hora}", "%Y-%m-%d %H:%M:%S")
                horas = round((dt_salida - dt_entrada).total_seconds() / 3600, 2)

                # Revisar si es festivo
                if FestivoDAO.es_festivo(fecha):
                    marcado_festivo = 1
                    valor_hora = TarifaDAO.obtener("festivo").valor
                else:
                    marcado_festivo = 0
                    valor_hora = TrabajadorDAO.obtener_valor_hora(trabajador_id)

                pago = round(horas * valor_hora)

                # Actualizar fila de entrada
                cursor.execute("""
                    UPDATE asistencias
                    SET horas = ?, valor_hora = ?, pago = ?, marcado_festivo = ?
                    WHERE id = ?
                """, (horas, valor_hora, pago, marcado_festivo, id_entrada))

        # Registrar la asistencia actual (entrada o salida)
        cursor.execute("""
            INSERT INTO asistencias (trabajador_id, fecha, hora, tipo, horas, valor_hora, pago, marcado_festivo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (trabajador_id, fecha, hora, tipo, horas, valor_hora, pago, marcado_festivo))

        conn.commit()
        conn.close()

    @staticmethod
    def obtener_ultimo_tipo(trabajador_id, fecha):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT tipo FROM asistencias
            WHERE trabajador_id = ? AND fecha = ?
            ORDER BY hora DESC LIMIT 1
        """, (trabajador_id, fecha))
        fila = cursor.fetchone()
        conn.close()
        return fila[0] if fila else None

    @staticmethod
    def obtener_por_rango(trabajador_id, fecha_inicio, fecha_fin):
        conn = obtener_conexion()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT fecha, hora, tipo, horas, valor_hora, pago
            FROM asistencias
            WHERE trabajador_id = ? AND fecha BETWEEN ? AND ?
            ORDER BY fecha, hora
        """, (trabajador_id, fecha_inicio, fecha_fin))
        registros = cursor.fetchall()
        conn.close()

        resultado = []
        entrada = None
        fecha_actual = ""
        for fila in registros:
            fecha, hora, tipo, horas, valor_hora, pago = fila

            if tipo == "entrada":
                entrada = hora
                fecha_actual = fecha
            elif tipo == "salida" and entrada:
                resultado.append(Asistencia(
                    id=None,
                    trabajador_id=trabajador_id,
                    fecha=fecha_actual,
                    hora_entrada=entrada,
                    hora_salida=hora,
                    horas=horas,
                    valor_hora=valor_hora,
                    pago=pago
                ))
                entrada = None

        return resultado
