class CampoAgricola:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre
        self.estaciones = []
        self.sensores_suelo = []
        self.sensores_cultivo = []

    def agregar_estacion(self, estacion):
        self.estaciones.append(estacion)

    def agregar_sensor_suelo(self, sensor):
        self.sensores_suelo.append(sensor)

    def agregar_sensor_cultivo(self, sensor):
        self.sensores_cultivo.append(sensor)