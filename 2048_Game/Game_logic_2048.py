import random

def start_game():
    matrix = [[0] * 4 for _ in range(4)]

    print("Welcome to the 2048 Game!")
    print("Use the WASD keys to move the tiles.")
    print("Combine tiles with the same number to create a tile with double the value.")
    print("The goal is to reach the 2048 tile!")
    
    add_new_2(matrix)
    add_new_2(matrix)
    return matrix
    
def add_new_2(matrix):
    empty_cells = [(i, j) for i in range(4) for j in range(4) if matrix[i][j] == 0]
    if empty_cells:
        i, j = random.choice(empty_cells)
        tof = random.randint(1, 10)
        if(tof <= 9):
            matrix[i][j] = 2
        else:
            matrix[i][j] = 4

def get_current_state(matrix):
    
    for row in matrix:
        if 2048 in row:
            return "WON"
    for row in matrix:
        if 0 in row:
            return "GAME NOT OVER"
    for i in range(4):
        for j in range(3):
            if matrix[i][j] == matrix[i][j + 1]:
                return "GAME NOT OVER"
    for i in range(3):
        for j in range(4):
            if matrix[i][j] == matrix[i + 1][j]:
                return "GAME NOT OVER"

    return "LOST"

def compress(matrix):
    nmatrix = [[0] * 4 for x in range(4)]
    for i in range(4):
        pos = 0
        for j in range(4):
            if matrix[i][j] != 0:
                nmatrix[i][pos] = matrix[i][j]
                pos += 1
    return nmatrix

def merge(matrix):
    for i in range(4):
        for j in range(3):
            if matrix[i][j] == matrix[i][j + 1] and matrix[i][j] != 0:
                matrix[i][j] *= 2
                matrix[i][j + 1] = 0
    return matrix

def reverse(matrix):
    nmatrix = [row[::-1] for row in matrix]
    return nmatrix

def transpose(matrix):
    nmatrix = [[matrix[j][i] for j in range(4)] for i in range(4)]
    return nmatrix

def move_left(matrix):
    matrix = compress(matrix)
    matrix = merge(matrix)
    matrix = compress(matrix)
    return matrix

def move_right(matrix):
    matrix = reverse(matrix)
    matrix = move_left(matrix)
    matrix = reverse(matrix)
    return matrix

def move_up(matrix):
    matrix = transpose(matrix)
    matrix = move_left(matrix)
    matrix = transpose(matrix)
    return matrix

def move_down(matrix):
    matrix = transpose(matrix)
    matrix = move_right(matrix)
    matrix = transpose(matrix)
    return matrix

        