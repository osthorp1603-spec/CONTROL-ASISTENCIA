# modelos/trabajador_model.py

class Trabajador:
    def __init__(self, id, nombre, valor_hora, estado="activo"):
        self.id = id
        self.nombre = nombre
        self.valor_hora = valor_hora
        self.estado = estado

    def __str__(self):
        return f"{self.nombre} - ${self.valor_hora} ({self.estado})"
