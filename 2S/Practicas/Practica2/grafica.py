import os

class Graficar:
    def __init__(self):
        self.grafico = ""
        self.txt = ''

    def graficarTurnos(self, turnos):
        self.grafico = ""
        self.grafico += """digraph TURNOS {
            graph [label="COLA DE TURNOS MEDICOS"
                labelloc="t"
                fontname="Helvetica,Arial,sans-serif"
                fontsize=16]\n"""
        self.graficar(turnos)
        self.txt = 'turnos.txt'
        with open(self.txt, 'w') as grafica:
            grafica.write(self.grafico)
        pdf = 'turnos.pdf'
        os.system("dot.exe -Tpdf " + self.txt + " -o " + pdf)
        os.system(pdf)

    def graficarTurnoAtendido(self, turno):
        self.grafico = ""
        self.grafico += """digraph TURNO_ATENDIDO {
            graph [label="TURNO ATENDIDO"
                labelloc="t"
                fontname="Helvetica,Arial,sans-serif"
                fontsize=16]\n"""
        self.graficarSingle(turno)
        self.txt = 'turnoAtendido.txt'
        with open(self.txt, 'w') as grafica:
            grafica.write(self.grafico)
        pdf = 'turnoAtendido.pdf'
        os.system("dot.exe -Tpdf " + self.txt + " -o " + pdf)
        os.system(pdf)

    def graficar(self, turnos):
        posicion = 0
        self.grafico += """            node [fontname="Helvetica,Arial,sans-serif"
                shape=record
                style=filled
                fillcolor=lightblue
                width=8]
            edge [dir="none"]\n"""
        
        if turnos is None:
            self.grafico += '            vacio[label="No hay turnos en espera"]\n'
        else:
            while turnos != None:
                posicion += 1
                self.grafico += f'            posicion{posicion}[label = <{{'
                self.grafico += f'<b>Turno #{turnos.dato.getNumero()}</b> |'
                self.grafico += f'Paciente: {turnos.dato.getNombrePaciente()}<br align="center"/>'
                self.grafico += f'Edad: {turnos.dato.getEdad()} anios<br align="center"/>|'
                self.grafico += f'Especialidad: {turnos.dato.getEspecialidad()}<br align="center"/>'
                self.grafico += f'Tiempo de atencion: {turnos.dato.getTiempoAtencion()}<br align="center"/>|'
                self.grafico += f'Tiempo total estimado: {turnos.dato.getTiempoTotal()}<br align="center"/>'
                self.grafico += f'Tiempo en cola: {turnos.dato.getTiempoEnCola()} min<br align="center"/>'
                self.grafico += '}>]\n'
                turnos = turnos.siguiente
                
            if posicion > 0:
                self.grafico += "            posicion1"
                numero = 1
                while posicion > 1:
                    numero += 1 
                    self.grafico += f"->posicion{numero}"
                    posicion -= 1
                    
        self.grafico += '\n}'

    def graficarSingle(self, turno):
        self.grafico += """            node [fontname="Helvetica,Arial,sans-serif"
                shape=record
                style=filled
                fillcolor=lightgreen
                width=8]
            edge [dir="none"]\n"""
        
        self.grafico += f'            turno_atendido[label = <{{'
        self.grafico += f'<b>Turno #{turno.dato.getNumero()}</b> |'
        self.grafico += f'Paciente: {turno.dato.getNombrePaciente()}<br align="center"/>'
        self.grafico += f'Edad: {turno.dato.getEdad()} anios<br align="center"/>|'
        self.grafico += f'Especialidad: {turno.dato.getEspecialidad()}<br align="center"/>'
        self.grafico += f'Tiempo de atencion: {turno.dato.getTiempoAtencion()}<br align="center"/>|'
        self.grafico += f'Tiempo total: {turno.dato.getTiempoTotal()}<br align="center"/>'
        self.grafico += f'Tiempo en cola: {turno.dato.getTiempoEnCola()} min<br align="center"/>'
        self.grafico += '}>]\n'
        self.grafico += '\n}'