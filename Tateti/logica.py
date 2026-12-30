# Logica del juego: la usan tanto la terminal (principal.py) como la web (index.html)
import random

profundidad_maxima = 9

def evaluar_tablero(tablero):
    combinaciones_ganadoras = [[0, 1, 2], [3, 4, 5], [6, 7, 8],  # Filas
                               [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columnas
                               [0, 4, 8], [2, 4, 6]  # Diagonales
                               ]
    for combinacion in combinaciones_ganadoras:
        a, b, c = combinacion
        if tablero[a] == tablero[b] and tablero[a] == tablero[c] and tablero[a] != "-":
            if tablero[a] == "X":
                return 1  # gana el jugador
            else:
                return -1  # gana la máquina
    if "-" not in tablero:
        return 0  # empate
    return None  # el juego no termino


def movimientos_legales(tablero):
    return [i for i, celda in enumerate(tablero) if celda == "-"] # son las celdas que no tienen ni X ni O


def minimax(tablero, profundidad, es_maximizando): # algoritmo que evalua las posiciones posibles pero ligeramente modificado
    resultado = evaluar_tablero(tablero)
    
    if resultado is not None:
        return resultado * (profundidad_maxima - profundidad + 1)

    
    if profundidad >= profundidad_maxima:  # Si se alcanza la profundidad máxima
        return 0  # Retornar 0 porque no se sabe si es una situación ganadora o perdedora
    
    if es_maximizando:
        mejor_valor = float("inf")
        for movimiento in movimientos_legales(tablero):
            tablero[movimiento] = "O"
            valor = minimax(tablero, profundidad + 1, False)
            tablero[movimiento] = "-"
            mejor_valor = min(mejor_valor, valor)
        return mejor_valor
    else:
        peor_valor = float("-inf")
        for movimiento in movimientos_legales(tablero):
            tablero[movimiento] = "X"
            valor = minimax(tablero, profundidad + 1, True)
            tablero[movimiento] = "-"
            peor_valor = max(peor_valor, valor)
        return peor_valor



def mejor_movimiento(tablero):
    mejor_puntaje = float("-inf")
    mejor_mov = None
    for movimiento in movimientos_legales(tablero):
        tablero[movimiento] = "O"
        puntaje = minimax(tablero, 0, False)
        tablero[movimiento] = "-"
        if mejor_puntaje == float("-inf"):
            mejor_puntaje = puntaje
            mejor_mov = movimiento
        elif puntaje < mejor_puntaje:
            mejor_puntaje = puntaje
            mejor_mov = movimiento

    return mejor_mov



def juego_terminado(tablero):
    return evaluar_tablero(tablero) is not None or "-" not in tablero


def linea_ganadora(tablero):
    for linea in ([0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]):
        a, b, c = linea
        if tablero[a] == tablero[b] == tablero[c] != "-":
            return linea
    return None


# Por nivel: (profundidad del minimax, probabilidad de equivocarse en cada jugada)
NIVELES = {1: (1, 0.4), 2: (3, 0.2), 3: (8, 0.03)}


def jugada_maquina(tablero, nivel):
    global profundidad_maxima
    profundidad_maxima, prob_error = NIVELES[nivel]
    mejor = mejor_movimiento(tablero)
    otras = [m for m in movimientos_legales(tablero) if m != mejor]
    if otras and random.random() < prob_error:
        return random.choice(otras)
    return mejor
