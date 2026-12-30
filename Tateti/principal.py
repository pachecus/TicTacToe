import os

import logica


def imprimir_tablero(tablero):
    os.system('cls')
    print("\n")
    print(tablero[0] + " | " + tablero[1] + " | " + tablero[2])
    print(tablero[3] + " | " + tablero[4] + " | " + tablero[5])
    print(tablero[6] + " | " + tablero[7] + " | " + tablero[8])
    print("\n")


def jugar():
    tablero = ["-" for _ in range(9)]

    while not logica.juego_terminado(tablero):
        imprimir_tablero(tablero)

        # Turno del jugador
        movimiento_valido = False
        while not movimiento_valido:
            movimiento = int(input("Ingresa tu movimiento (0-8): "))
            if tablero[movimiento] == "-":
                tablero[movimiento] = "X"
                movimiento_valido = True
            else:
                print("Movimiento inválido. Inténtalo de nuevo.")

        if logica.juego_terminado(tablero):
            break

        # Turno de la maquina
        movimiento_ia = logica.mejor_movimiento(tablero)
        tablero[movimiento_ia] = "O"

    imprimir_tablero(tablero)

    resultado = logica.evaluar_tablero(tablero)
    if resultado == 1:
        print("¡Ganaste!")
    elif resultado == -1:
        print("La IA ganó.")
    else:
        print("Empate.")


jugar()
