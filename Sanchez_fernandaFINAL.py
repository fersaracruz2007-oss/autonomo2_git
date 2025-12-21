#JUEGO FINAL PIEDRA, PAPEL O TIJERA CON INTERFAZ GRÁFICA
#VALOR AGREGADO: INTERFAZ GRÁFICA CON TKINTER
#vALOR AGREGADO: SISTEMA DE PUNTAJE


import tkinter as tk
from tkinter import messagebox
import random

# ---------------- VARIABLES GLOBALES ----------------
jugador = ""
puntaje_jugador = 0
puntaje_pc = 0
empates = 0

opciones = ["Piedra", "Papel", "Tijera"]

# ---------------- FUNCIONES ----------------
def iniciar_juego():
    global jugador
    jugador = entry_nombre.get()

    if jugador.strip() == "":
        messagebox.showwarning("Advertencia", "Por favor ingresa tu nombre")
        return

    label_bienvenida.config(text=f"¡Bienvenida/o {jugador}! Escoge tu jugada y desafía a la computadora ✨")
    frame_inicio.pack_forget()
    frame_juego.pack()

def jugar(eleccion_jugador):
    global puntaje_jugador, puntaje_pc, empates

    eleccion_pc = random.choice(opciones)

    label_jugador.config(text=f"{jugador} eligió: {eleccion_jugador}")
    label_pc.config(text=f"La computadora eligió: {eleccion_pc}")

    if eleccion_jugador == eleccion_pc:
        empates += 1
        resultado = "🤝 Empate"
    elif (eleccion_jugador == "Piedra" and eleccion_pc == "Tijera") or \
         (eleccion_jugador == "Papel" and eleccion_pc == "Piedra") or \
         (eleccion_jugador == "Tijera" and eleccion_pc == "Papel"):
        puntaje_jugador += 1
        resultado = "🎉 ¡Ganaste!"
    else:
        puntaje_pc += 1
        resultado = "😢 Perdiste"

    label_resultado.config(text=resultado)
    actualizar_puntaje()

def actualizar_puntaje():
    label_puntaje.config(
        text=f"{jugador}: {puntaje_jugador}  |  PC: {puntaje_pc}  |  Empates: {empates}"
    )

def salir_juego():
    respuesta = messagebox.askyesno("Salir", "¿Deseas salir del juego?")
    if respuesta:
        messagebox.showinfo("Despedida", f"Gracias por jugar, {jugador} 👋")
        ventana.destroy()

# ---------------- INTERFAZ ----------------
ventana = tk.Tk()
ventana.title("Piedra, Papel o Tijera")
ventana.geometry("600x500")
ventana.configure(bg="#f7d9e3")

# -------- FRAME INICIO --------
frame_inicio = tk.Frame(ventana, bg="#f7d9e3")
frame_inicio.pack(expand=True)

label_titulo = tk.Label(
    frame_inicio, text="Piedra, Papel o Tijera",
    font=("Comic Sans MS", 22, "bold"), bg="#f7d9e3"
)
label_titulo.pack(pady=20)

label_nombre = tk.Label(
    frame_inicio, text="Ingresa tu nombre:",
    font=("Comic Sans MS", 14), bg="#f7d9e3"
)
label_nombre.pack()

entry_nombre = tk.Entry(frame_inicio, font=("Comic Sans MS", 14))
entry_nombre.pack(pady=10)

btn_iniciar = tk.Button(
    frame_inicio, text="Iniciar juego",
    font=("Comic Sans MS", 14),
    bg="#f4b6c2", command=iniciar_juego
)
btn_iniciar.pack(pady=20)

# -------- FRAME JUEGO --------
frame_juego = tk.Frame(ventana, bg="#f7d9e3")

label_bienvenida = tk.Label(
    frame_juego, text="",
    font=("Comic Sans MS", 16, "bold"), bg="#f7d9e3"
)
label_bienvenida.pack(pady=10)

label_puntaje = tk.Label(
    frame_juego, text="",
    font=("Comic Sans MS", 14), bg="#f7d9e3"
)
label_puntaje.pack(pady=10)

frame_botones = tk.Frame(frame_juego, bg="#f7d9e3")
frame_botones.pack(pady=20)

for opcion in opciones:
    tk.Button(
        frame_botones, text=opcion,
        font=("Comic Sans MS", 14),
        width=10, bg="#cdb4db",
        command=lambda o=opcion: jugar(o)
    ).pack(side="left", padx=10)

label_jugador = tk.Label(frame_juego, text="", bg="#f7d9e3", font=("Comic Sans MS", 12))
label_jugador.pack()

label_pc = tk.Label(frame_juego, text="", bg="#f7d9e3", font=("Comic Sans MS", 12))
label_pc.pack()

label_resultado = tk.Label(
    frame_juego, text="",
    font=("Comic Sans MS", 18, "bold"), bg="#f7d9e3"
)
label_resultado.pack(pady=20)

btn_salir = tk.Button(
    frame_juego, text="Salir del juego",
    font=("Comic Sans MS", 12),
    bg="#ffb3c6", command=salir_juego
)
btn_salir.pack(pady=10)

ventana.mainloop()
