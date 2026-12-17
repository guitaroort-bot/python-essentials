# Juego de tic-tac- toe en Python

import random


def display_board(board):

    # Bucle para mostrar el diseño del tablero
    for row in board:
        print("+-------+-------+-------+")
        print("|       |       |       |")
        print("|   {}   |   {}   |   {}   |".format(row[0], row[1], row[2]))
        print("|       |       |       |")
    print("+-------+-------+-------+")


# Tablero de prueba 
tablero_prueba = [
    [1, 2, 3],
    [4, "X", 6],
    [7, 8, 9]
]

# Definiendo la función para ingresar el movimiento del jugador
def enter_move(board):
    while True:
        try:
            move = int(input("Insgrese su movimiento del 1 al 9: "))
            if move < 1 or move > 9:
                print("Moviemiento invalido. Vuelva a intentarlo.")
                continue
            row = (move - 1) // 3
            col = (move - 1) % 3
            if board[row][col] in ["X", "O"]:
                print("Esa posición ya está ocupada. Vuelva a intentarlo.")
                continue
            board[row][col] = "O"
            break
        except ValueError:
            print("Por favor, ingrese un número válido.")

# Definiendo funcion para examinar los espacios vacios del tablero
def make_list_of_free_fields(board):
    free_fields = []
    for row in range(3):
        for col in range(3):
            if board[row][col] not in ["X", "O"]:
                free_fields.append((row, col))
    return free_fields
# Definiendo la funciona para determinar si hay un ganador
def victory_for(board, sign):
    # Comprobando filas
    for row in board:
        if all(cell == sign for cell in row):
            return True

    # Comprobando columnas
    for col in range(3):
        if all(board[row][col] == sign for row in range(3)):
            return True

    # Comprobando diagonales
    if all(board[i][i] == sign for i in range(3)) or all(board[i][2 - i] == sign for i in range(3)):
        return True

    return False

# Funcion que determina el movimiento de la maquina
def draw_move(board):
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        row, col = random.choice(free_fields)
        board[row][col] = "X"

board = [
    [1, 2, 3],
    [4, "X", 6],
    [7, 8, 9]
]

while True:
    display_board(board)
    enter_move(board)
    if victory_for(board, "O"):
        display_board(board)
        print("¡Felicidades! ¡Has ganado!")
        break
    if not make_list_of_free_fields(board):
        display_board(board)
        print("¡Es un empate!")
        break
        
    draw_move(board)
    if victory_for(board, "X"):
        display_board(board)
        print("¡La máquina ha ganado!")
        break
    if not make_list_of_free_fields(board):
        display_board(board)
        print("¡Es un empate!")
        break