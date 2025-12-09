from modules.gui_manager import crear_ventana
from modules.audio_manager import escuchar
from modules.command_processor import procesar_comando
import tkinter as tk

def main():
    #Creamos la ventana y obtenemos los widgets
    ventana, canvas, rojo, amarillo, verde, texto_label, resultado_label = crear_ventana()

    #Función que se ejecuta al pulsar el botón "Escuchar"
    def esjecutar_reconocimiento():
        texto_label.config(text="Escuchando... Habla ahora")
        ventana.update()
        texto=escuchar()
        #Mostrar lo que el sistema interpretó
        texto_label.config(text=f"Nuestro sistema de inteligenciaa interpreta: {texto if texto else 'No se entendió'}")
        ventana.update()
        procesar_comando(texto, canvas,(rojo, amarillo, verde), resultado_label, ventana)

        #Botón para activar el reconocimiento
        boton= tk.Button(ventana, text="Escuchar", command=esjecutar_reconocimiento,
                         font=("Arial", 14), bg="#00ffcc", fg="black", width=15, height=2)
        boton.pack(pady=20)

        ventana.mainloop()
    
    if __name__ == "__main__":
        main()
