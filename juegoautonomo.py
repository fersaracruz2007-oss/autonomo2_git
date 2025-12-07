#Juego piedra, papel o tijera
nombre=input("Ingrese su nombre: ")
print("Bienvenido al juego, " + nombre)

mensaje = "Jugador, seleccione solo una opcion"

import random 

opciones = {
    1: "piedra",
    2: "papel",
    3: "tijera"
}

jugar = True
while jugar:
    while True:
        print(mensaje)
        print(opciones)

        opcion_usuario = input("Ingrese su opcion: ")
        if opcion_usuario.isdigit() and int(opcion_usuario) in opciones:
            opcion_usuario = int(opcion_usuario)
            print("Usted ha seleccionado: ", opciones[opcion_usuario])
            break
        else:
            print("Opcion invalida. Intentelo de nuevo.")

    #La computadora seleccionara una opcion aleatoria
    opcion_computadora = random.randint(1, 3)
    print("La computadora ha seleccionado: ", opciones[opcion_computadora])

    #La comparacion de opciones
    if opcion_usuario == opcion_computadora:
        print("Empate!")
    elif (opcion_usuario == 1 and opcion_computadora == 3) or \
         (opcion_usuario == 2 and opcion_computadora == 1) or \
         (opcion_usuario == 3 and opcion_computadora == 2):
        print ("Excelente " + nombre , "has ganado!")
    else:
        print ("La computadora ha ganado, suerte para la proxima!")

    #Se le pregunta al jugador si desea seguir el juego
    respuesta = input("¿Desea seguir jugando? (s/n): ")
    if respuesta.lower() != "s":
        jugar = False
        print("Gracias por jugar!")