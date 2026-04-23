def solve(n, col, board):
    """
    ALGORITHM: Backtracking for N-Queens

    1. If all queens are placed (col == n) → return True.
    2. For each row in the current column:
          a. Check if position is safe.
          b. Place the queen.
          c. Recursively place remaining queens.
          d. If failed → remove queen (backtrack).
    3. If no row is valid → return False.
    """

    # All queens placed
    if col == n:
        return True

    # Try placing queen in each row
    for row in range(n):

        if safe(board, row, col, n):

            board[row][col] = 1   # Place queen

            # Recur for next column
            if solve(n, col + 1, board):
                return True

            board[row][col] = 0   # Backtrack (remove queen)

    return False


def safe(board, row, col, n):
    """
    Check whether a queen can be placed at board[row][col]
    """

    # Check left side of same row
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper-left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower-left diagonal
    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


n = int(input("N: "))

board = [[0] * n for _ in range(n)]

if solve(n, 0, board):

    print("Solution:\n")

    for row in board:
        print(row)

else:
    print("No Solution")