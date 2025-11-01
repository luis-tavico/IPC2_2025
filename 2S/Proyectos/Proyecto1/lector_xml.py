import xml.etree.ElementTree as ET
from campo import CampoAgricola
from estacion import EstacionBase
from sensor_suelo import SensorSuelo
from sensor_cultivo import SensorCultivo

def cargar_archivo_xml(ruta_archivo):
    campos = []

    try:
        tree = ET.parse(ruta_archivo)
        root = tree.getroot()

        for campo_xml in root.findall("campo"):
            campo_id = campo_xml.get("id")
            campo_nombre = campo_xml.get("nombre")
            campo = CampoAgricola(campo_id, campo_nombre)

            # Estaciones base
            for estacion_xml in campo_xml.find("estacionesBase").findall("estacion"):
                id_estacion = estacion_xml.get("id")
                nombre_estacion = estacion_xml.get("nombre")
                estacion = EstacionBase(id_estacion, nombre_estacion)
                campo.agregar_estacion(estacion)

            # Sensores de suelo
            for sensor_suelo_xml in campo_xml.find("sensoresSuelo").findall("sensorS"):
                id_sensor = sensor_suelo_xml.get("id")
                nombre_sensor = sensor_suelo_xml.get("nombre")
                sensor = SensorSuelo(id_sensor, nombre_sensor)

                for freq in sensor_suelo_xml.findall("frecuencia"):
                    id_estacion = freq.get("idEstacion")
                    valor = int(freq.text.strip())
                    sensor.frecuencias[id_estacion] = valor

                campo.agregar_sensor_suelo(sensor)

            # Sensores de cultivo
            for sensor_cultivo_xml in campo_xml.find("sensoresCultivo").findall("sensorT"):
                id_sensor = sensor_cultivo_xml.get("id")
                nombre_sensor = sensor_cultivo_xml.get("nombre")
                sensor = SensorCultivo(id_sensor, nombre_sensor)

                for freq in sensor_cultivo_xml.findall("frecuencia"):
                    id_estacion = freq.get("idEstacion")
                    valor = int(freq.text.strip())
                    sensor.frecuencias[id_estacion] = valor

                campo.agregar_sensor_cultivo(sensor)

            campos.append(campo)

    except Exception as e:
        print(f"Error al cargar el archivo XML: {e}")

    return campos