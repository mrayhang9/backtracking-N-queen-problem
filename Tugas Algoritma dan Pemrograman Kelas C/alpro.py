import time

N = 4

def print_board(board):
    for row in board:
        print(" ".join(row))
    print("-" * 10)

def is_safe(board, row, col):
    # cek kolom
    for i in range(row):
        if board[i][col] == 'Q':
            return False

    # cek diagonal kiri atas
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1

    # cek diagonal kanan atas
    i, j = row - 1, col + 1
    while i >= 0 and j < N:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j += 1

    return True

def solve_nqueen(board, row):
    if row == N:
        print("Solusi ditemukan:")
        print_board(board)
        return True

    for col in range(N):
        if is_safe(board, row, col):
            board[row][col] = 'Q'
            print(f"Taruh Q di ({row},{col})")
            print_board(board)
            time.sleep(0.3)

            if solve_nqueen(board, row + 1):
                return True

            # backtracking
            board[row][col] = '.'
            print(f"Backtracking dari ({row},{col})")
            print_board(board)
            time.sleep(0.3)

    return False


# inisialisasi papan
board = [['.' for _ in range(N)] for _ in range(N)]

solve_nqueen(board, 0)