import Game_logic_2048 as game_logic


def print_board(matrix):
    border = "+----+----+----+----+"
    print(border)
    for row in matrix:
        cells = []
        for value in row:
            cells.append(f"{str(value).center(4)}")
        print("|" + "|".join(cells) + "|")
        print(border)


if __name__ == "__main__":
    matrix = game_logic.start_game()
    print_board(matrix)
    while True:
        x = input("Enter the direction (W/A/S/D) or Q to quit: ").strip().upper()
        if x == 'Q':
            print("Thanks for playing!")
            break
        if x == 'W':
            matrix = game_logic.move_up(matrix)
            state = game_logic.get_current_state(matrix)
            if state == "GAME NOT OVER":
                game_logic.add_new_2(matrix)
            else:
                print_board(matrix)
                print(state)
                break
        elif x == 'S':
            matrix = game_logic.move_down(matrix)
            state = game_logic.get_current_state(matrix)
            if state == "GAME NOT OVER":
                game_logic.add_new_2(matrix)
            else:
                print_board(matrix)
                print(state)
                break
        elif x == 'A':
            matrix = game_logic.move_left(matrix)
            state = game_logic.get_current_state(matrix)
            if state == "GAME NOT OVER":
                game_logic.add_new_2(matrix)
            else:
                print_board(matrix)
                print(state)
                break
        elif x == 'D':
            matrix = game_logic.move_right(matrix)
            state = game_logic.get_current_state(matrix)
            if state == "GAME NOT OVER":
                game_logic.add_new_2(matrix)
            else:
                print_board(matrix)
                print(state)
                break
        else:
            print("Invalid input. Please enter W, A, S, D, or Q.")
            continue

        print_board(matrix)
        print(state)


