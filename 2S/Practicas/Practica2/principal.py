import tkinter as tk
from tkinter import messagebox
from listaEnlazada import ListaEnlazada
from modeloTurno import Turno
from grafica import Graficar

class Principal:
    def __init__(self, root):
        self.turnos = ListaEnlazada()
        self.root = root
        self.root.title("Sistema de Gestion de Turnos Medicos")
        self.root.geometry("450x350")
        self.root.config(bg="#e8f4f8")
        
        self.numeroTurno = 0
        self.tiempoAcumulado = 0
        
        # Tiempos de atencion por especialidad
        self.tiempos_especialidad = {
            "Medicina General": 10,
            "Pediatria": 15,
            "Ginecologia": 20,
            "Dermatologia": 25
        }

        # Titulo
        title_label = tk.Label(self.root, text="Sistema de Turnos Medicos", 
                              font=("Helvetica", 18, "bold"), bg="#e8f4f8", fg="#2c3e50")
        title_label.pack(pady=20)

        # Subtitulo
        subtitle_label = tk.Label(self.root, text="Clinica de Atencion General", 
                                 font=("Helvetica", 12), bg="#e8f4f8", fg="#34495e")
        subtitle_label.pack(pady=5)

        # Botones
        self.botonNuevoTurno = tk.Button(self.root, text="Nuevo Turno", 
                                        font=("Helvetica", 12, "bold"), 
                                        bg="#27ae60", fg="white", 
                                        command=self.nuevo_turno,
                                        relief="raised", bd=3)
        self.botonNuevoTurno.pack(pady=10, ipadx=20)

        self.botonAtenderPaciente = tk.Button(self.root, text="Atender Paciente", 
                                             font=("Helvetica", 12, "bold"), 
                                             bg="#3498db", fg="white", 
                                             command=self.atender_paciente,
                                             relief="raised", bd=3)
        self.botonAtenderPaciente.pack(pady=10, ipadx=20)

        self.botonVerTurnos = tk.Button(self.root, text="Ver Cola de Turnos", 
                                       font=("Helvetica", 12, "bold"), 
                                       bg="#e67e22", fg="white", 
                                       command=self.ver_turnos,
                                       relief="raised", bd=3)
        self.botonVerTurnos.pack(pady=10, ipadx=20)

        self.botonSalir = tk.Button(self.root, text="Salir", 
                                   font=("Helvetica", 12, "bold"), 
                                   bg="#95a5a6", fg="white", 
                                   command=self.salir,
                                   relief="raised", bd=3)
        self.botonSalir.pack(pady=10, ipadx=20)

        # Informacion del sistema
        info_frame = tk.Frame(self.root, bg="#e8f4f8")
        info_frame.pack(pady=20)
        
        info_label = tk.Label(info_frame, text="Sistema FIFO - Primer en llegar, primer en ser atendido", 
                             font=("Helvetica", 10, "italic"), bg="#e8f4f8", fg="#7f8c8d")
        info_label.pack()

    def nuevo_turno(self):
        ventanaNuevoTurno = tk.Toplevel(self.root)
        ventanaNuevoTurno.title("Registrar Nuevo Turno")
        ventanaNuevoTurno.geometry("400x550")
        ventanaNuevoTurno.config(bg="#f8f9fa")
        
        # Titulo de la ventana
        titulo = tk.Label(ventanaNuevoTurno, text="Registro de Nuevo Turno", 
                         font=("Helvetica", 16, "bold"), bg="#f8f9fa", fg="#2c3e50")
        titulo.pack(pady=20)
        
        # Frame principal
        frame_principal = tk.Frame(ventanaNuevoTurno, bg="#f8f9fa")
        frame_principal.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Nombre del paciente
        tk.Label(frame_principal, text="Nombre del Paciente:", 
                font=("Helvetica", 12, "bold"), bg="#f8f9fa").pack(anchor="w", pady=5)
        entry_paciente = tk.Entry(frame_principal, font=("Helvetica", 12), width=30)
        entry_paciente.pack(pady=5, fill="x")
        
        # Edad del paciente
        tk.Label(frame_principal, text="Edad del Paciente:", 
                font=("Helvetica", 12, "bold"), bg="#f8f9fa").pack(anchor="w", pady=5)
        entry_edad = tk.Entry(frame_principal, font=("Helvetica", 12), width=30)
        entry_edad.pack(pady=5, fill="x")
        
        # Especialidad medica
        tk.Label(frame_principal, text="Especialidad Medica:", 
                font=("Helvetica", 12, "bold"), bg="#f8f9fa").pack(anchor="w", pady=5)
        
        especialidades = list(self.tiempos_especialidad.keys())
        combo_especialidad = tk.StringVar()
        combo_especialidad.set(especialidades[0])
        dropdown_especialidad = tk.OptionMenu(frame_principal, combo_especialidad, *especialidades)
        dropdown_especialidad.config(font=("Helvetica", 11), width=25)
        dropdown_especialidad.pack(pady=5, fill="x")
        
        # Informacion de tiempos
        info_frame = tk.Frame(frame_principal, bg="#f8f9fa", relief="groove", bd=2)
        info_frame.pack(pady=20, fill="x")
        
        tk.Label(info_frame, text="Tiempos de Atencion por Especialidad:", 
                font=("Helvetica", 11, "bold"), bg="#f8f9fa").pack(pady=5)
        
        for esp, tiempo in self.tiempos_especialidad.items():
            tk.Label(info_frame, text=f"• {esp}: {tiempo} minutos", 
                    font=("Helvetica", 10), bg="#f8f9fa", fg="#34495e").pack(anchor="w", padx=10)
        
        def confirmar_turno():
            nombre_paciente = entry_paciente.get().strip()
            edad_str = entry_edad.get().strip()
            especialidad = combo_especialidad.get()
            
            if not nombre_paciente:
                messagebox.showwarning("Campo vacio", "Debe ingresar el nombre del paciente.")
                return
                
            if not edad_str:
                messagebox.showwarning("Campo vacio", "Debe ingresar la edad del paciente.")
                return
                
            try:
                edad = int(edad_str)
                if edad <= 0 or edad > 150:
                    messagebox.showwarning("Edad invalida", "La edad debe estar entre 1 y 150 años.")
                    return
            except ValueError:
                messagebox.showwarning("Edad invalida", "La edad debe ser un numero entero.")
                return
            
            # Crear turno
            self.numeroTurno += 1
            tiempo_atencion = self.tiempos_especialidad[especialidad]
            tiempo_total = self.tiempoAcumulado + tiempo_atencion
            
            nuevoTurno = Turno(
                self.numeroTurno,
                nombre_paciente,
                edad,
                especialidad,
                f"{tiempo_atencion} min",
                f"{tiempo_total} min",
                self.tiempoAcumulado
            )
            
            self.turnos.push(nuevoTurno)
            self.tiempoAcumulado += tiempo_atencion
            
            messagebox.showinfo("Turno Registrado", 
                              f"Turno #{self.numeroTurno} registrado exitosamente.\n\n"
                              f"Paciente: {nombre_paciente}\n"
                              f"Edad: {edad} años\n"
                              f"Especialidad: {especialidad}\n"
                              f"Tiempo estimado de atencion: {tiempo_atencion} min\n"
                              f"Tiempo total estimado: {tiempo_total} min")
            
            ventanaNuevoTurno.destroy()
        
        # Botones
        frame_botones = tk.Frame(frame_principal, bg="#f8f9fa")
        frame_botones.pack(pady=20)
        
        boton_confirmar = tk.Button(frame_botones, text="Confirmar Turno", 
                                   font=("Helvetica", 12, "bold"), 
                                   bg="#27ae60", fg="white", 
                                   command=confirmar_turno,
                                   relief="raised", bd=3)
        boton_confirmar.pack(side="left", padx=10)
        
        boton_cancelar = tk.Button(frame_botones, text="Cancelar", 
                                  font=("Helvetica", 12, "bold"), 
                                  bg="#e74c3c", fg="white", 
                                  command=ventanaNuevoTurno.destroy,
                                  relief="raised", bd=3)
        boton_cancelar.pack(side="left", padx=10)

    def atender_paciente(self):
        turnoAtendido = self.turnos.pop()
        if turnoAtendido != None:
            # Actualizar tiempo acumulado
            tiempo_atencion = self.tiempos_especialidad[turnoAtendido.dato.getEspecialidad()]
            self.tiempoAcumulado -= tiempo_atencion
            if self.tiempoAcumulado < 0:
                self.tiempoAcumulado = 0
            
            # Generar grafica del turno atendido
            grafica = Graficar()
            grafica.graficarTurnoAtendido(turnoAtendido)
            
            messagebox.showinfo("Paciente Atendido", 
                              f"Turno #{turnoAtendido.dato.getNumero()} atendido exitosamente.\n\n"
                              f"Paciente: {turnoAtendido.dato.getNombrePaciente()}\n"
                              f"Edad: {turnoAtendido.dato.getEdad()} años\n"
                              f"Especialidad: {turnoAtendido.dato.getEspecialidad()}\n"
                              f"Tiempo de atencion: {turnoAtendido.dato.getTiempoAtencion()}")
        else:
            messagebox.showwarning("No hay turnos", "¡No hay pacientes en espera!")

    def ver_turnos(self):
        turnos = self.turnos.values()
        if turnos == None:
            messagebox.showinfo("Cola vacia", "No hay turnos pendientes en este momento.")
        else:
            grafica = Graficar()
            grafica.graficarTurnos(turnos)

    def salir(self):
        confirmacion = messagebox.askyesno("Confirmar Salida", 
                                         "¿Esta seguro de que desea salir del sistema?")
        if confirmacion:
            self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = Principal(root)
    root.mainloop()