# TicTacToe
 Es un pequeño juego de TicTacToe hecho en pyhton y es de un jugador. Hay un algoritmo que decide cual es el mejor movimiento dado un estado del tablero.

## Jugar en el navegador
**[Jugar ahora](https://pachecus.github.io/TicTacToe/)**

La página (`index.html`) corre el mismo código Python con Pyodide y tiene 3 niveles:

| Nivel | Profundidad del minimax | Probabilidad de error por jugada |
|---|---|---|
| Fácil | 1 | 40% |
| Medio | 3 | 20% |
| Difícil | 8 | 3% |

Para probarla en local, desde la carpeta del repo:

    python -m http.server 8000

y abrir http://localhost:8000

## Jugar en la terminal
    python Tateti/principal.py
