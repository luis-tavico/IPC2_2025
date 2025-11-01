class Turno:
    def __init__(self, numero, nombrePaciente, edad, especialidad, tiempoAtencion, tiempoTotal, tiempoEnCola):
        self.numero = numero
        self.nombrePaciente = nombrePaciente
        self.edad = edad
        self.especialidad = especialidad
        self.tiempoAtencion = tiempoAtencion
        self.tiempoTotal = tiempoTotal
        self.tiempoEnCola = tiempoEnCola

    def getNumero(self):
        return self.numero

    def getNombrePaciente(self):
        return self.nombrePaciente

    def getEdad(self):
        return self.edad

    def getEspecialidad(self):
        return self.especialidad

    def getTiempoAtencion(self):
        return self.tiempoAtencion

    def getTiempoTotal(self):
        return self.tiempoTotal

    def getTiempoEnCola(self):
        return self.tiempoEnCola

    def setNumero(self, numero):
        self.numero = numero

    def setNombrePaciente(self, nombrePaciente):
        self.nombrePaciente = nombrePaciente

    def setEdad(self, edad):
        self.edad = edad

    def setEspecialidad(self, especialidad):
        self.especialidad = especialidad

    def setTiempoAtencion(self, tiempoAtencion):
        self.tiempoAtencion = tiempoAtencion

    def setTiempoTotal(self, tiempoTotal):
        self.tiempoTotal = tiempoTotal

    def setTiempoEnCola(self, tiempoEnCola):
        self.tiempoEnCola = tiempoEnCola