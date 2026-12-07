import threading

import tkinter as tk
from tkinter import ttk

pause_event = threading.Event()

pause_event.set()


def esperar_si_pausado():
    pause_event.wait()


def crear_ventana_control():

    ventana = tk.Tk()

    ventana.title("ORION RPA - Control")
    ventana.geometry("350x190")
    ventana.resizable(False, False)

    ventana.attributes("-topmost", True)

    estado = tk.StringVar(value="ESTADO: EJECUTANDO")

    titulo = ttk.Label(ventana, text="ORION RPA", font=("Arial", 16, "bold"))

    titulo.pack(pady=10)

    etiqueta_estado = ttk.Label(ventana, textvariable=estado, font=("Arial", 11))

    etiqueta_estado.pack(pady=5)

    def pausar():

        pause_event.clear()

        estado.set("ESTADO: PAUSADO")

        print("RPA PAUSADO")

    def continuar():

        pause_event.set()

        estado.set("ESTADO: EJECUTANDO")

        print("RPA CONTINUANDO")

    frame_botones = ttk.Frame(ventana)

    frame_botones.pack(pady=15)

    boton_pausar = ttk.Button(frame_botones, text="PAUSAR", command=pausar)

    boton_pausar.grid(row=0, column=0, padx=10)

    boton_continuar = ttk.Button(frame_botones, text="CONTINUAR", command=continuar)

    boton_continuar.grid(row=0, column=1, padx=10)

    ventana.mainloop()


def iniciar_ventana_control():
    """Abre la ventana de pausa en otro hilo."""
    hilo_control = threading.Thread(target=crear_ventana_control, daemon=True)

    hilo_control.start()

    print("Ventana de control iniciada.")
