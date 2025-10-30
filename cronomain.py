import tkinter as tk

class Cronometro:
    def __init__(self, master) :
        self.master = master
        self.minutos = 0
        self.segundos = 0
        self.milisegundos = 0
        self.corriendo = False

        self.display = tk.StringVar()
        self.actualizar_display ("00:00.000")

        #Ventana Principañ
        self.master.title("Cronómetro")
        self.master.configure(bg="#050a0f")
        self.master.geometry("400x300")

        #Etiqueta del tiempo
        self.display_label = tk.Button(master, textvariable=self.display,
                                    font=("Comic Sans MS", 36), 
                                    bg="#0d1013", fg="#dbd1d1")
        self.display_label.pack(pady=20)

        #frame de botones
        self.button_frame = tk.Frame(master, bg="#09071D")
        self.button_frame.pack()

        # Boton iniciar
        self.start_button = tk.Button(self.button_frame, text="Iniciar", 
                                    command=self.iniciar, bg="#36aa66",
                                    fg="#ffffff")
        self.start_button.pack(side=tk. LEFT, padx=5, pady=10)
    
        # Boton pausar

        self.stop_button = tk.Button(self.button_frame, text="Pausar",
                                    command=self.detener, bg="#e74c3c",
                                    fg="#ffffff")
        self.stop_button.pack(side=tk.LEFT, padx=5, pady=10)

        # Boton reinciar

        self.reset_button = tk.Button(self.button_frame, text="Reiniciar",
                                    command=self.reiniciar, bg="#3498db",
                                    fg="#ffffff")
        self.reset_button.pack(side=tk.RIGHT, padx=5, pady=10)


    # actualizar_display
    def actualizar_display(self, tiempo) :
        self.display.set(tiempo)

    # iniciar
    def iniciar(self) :
        if not self.corriendo:
            self.corriendo = True
            self.actualizar_cronometro()

    # detener

    def detener(self):
        self.corriendo = False

    # reiniciar
    def reiniciar(self):
        self.minutos = 0
        self.segundos = 0
        self.milisegundos = 0
        self.actualizar_display ("00:00.000")

    def actualizar_cronometro(self):
        if self.corriendo:
            self.milisegundos+= 10
            if self.milisegundos >= 1000:
                self.milisegundos = 0
            self.segundos += 1
            if self.segundos == 60:
               self.segundos = 0
               self.minutos += 1 
            
        
            tiempo_formateado = f"{self.minutos:02}:{self.segundos:02}.{self.milisegundos:03}"
            self.actualizar_display(tiempo_formateado)
            self.master.after(10, self.actualizar_cronometro)

if __name__ == "__main__":
    root = tk.Tk()
    cronometro = Cronometro(root)
    root.mainloop()
