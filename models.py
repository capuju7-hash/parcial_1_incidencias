class Incidencia:
    def __init__(self, codigo, usuario, descripcion):
        self.codigo = codigo
        self.usuario = usuario
        self.descripcion = descripcion

    def resumen(self):
        return f"{self.codigo} - {self.usuario} - {self.descripcion}"


class IncidenciaSoftware(Incidencia):
    def __init__(self, codigo, usuario, descripcion, aplicacion):
        super().__init__(codigo, usuario, descripcion)
        self.aplicacion = aplicacion

    def resumen(self):
        return f"[SOFTWARE] {self.codigo} - {self.usuario} - {self.aplicacion} - {self.descripcion}"


class IncidenciaHardware(Incidencia):
    def __init__(self, codigo, usuario, descripcion, dispositivo):
        super().__init__(codigo, usuario, descripcion)
        self.dispositivo = dispositivo

    def resumen(self):
        return f"[HARDWARE] {self.codigo} - {self.usuario} - {self.dispositivo} - {self.descripcion}"