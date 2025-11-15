def print_board(board):
    for row in board:
        print(' | '.join(row))
    print('-' * 5)

def check_win(board, player):
    win_conditions = [
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]]
    ]
    return [player, player, player] in win_conditions

def tic_tac_toe():
    board = [[' '] * 3 for _ in range(3)]
    player = 'X'

    for _ in range(9):
        print_board(board)
        row = int(input(f"Player {player}, enter row (0-2): "))
        col = int(input(f"Player {player}, enter col (0-2): "))

        # Check valid move
        if board[row][col] == ' ':
            board[row][col] = player
        else:
            print("Invalid move, try again.")
            continue

        # Check win
        if check_win(board, player):
            print_board(board)
            print(f"Player {player} wins!")
            return

        # Switch player
        player = 'O' if player == 'X' else 'X'

    print_board(board)
    print("It's a draw!")

tic_tac_toe()
